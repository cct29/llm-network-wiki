"""Technical check of the Networking 101 deck (pages/index.html).

Checks:
  1. The HTML parses, end tags match start tags, and <html lang="en"> is set.
  2. No external URL except GitHub wiki links (WIKI_BASE) and source URLs from raw/*.md.
  3. Every in-page link works: "#N" is a valid slide number, "#id" matches an element id.
  4. Every aria-labelledby id exists, and no id is used twice.
  5. Every wiki page named in a slide's data-wiki attribute exists in wiki/.
  6. WIKI_BASE is defined once and points to <owner>/llm-wiki. The owner is the
     OWNER placeholder or a GitHub account name.
  7. The slide count matches the table in pages/build/slide-plan.md.

Usage (from the project root): python tools/check_deck.py [path/to/index.html]
Exit code 0 when all checks pass, 1 otherwise.
"""
from __future__ import annotations

import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr",
        "path", "rect", "ellipse", "circle", "line", "polyline", "polygon"}
URL_RE = re.compile(r"https?://[^\s\"'<>]+")


class DeckParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, int]] = []
        self.errors: list[str] = []
        self.ids: dict[str, int] = {}
        self.hrefs: list[tuple[str, int]] = []
        self.labelledby: list[tuple[str, int]] = []
        self.slides: list[dict[str, str]] = []
        self.lang: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        line = self.getpos()[0]
        if tag == "html":
            self.lang = a.get("lang")
        if "id" in a:
            self.ids[a["id"]] = self.ids.get(a["id"], 0) + 1
        for attr in ("href", "src"):
            if attr in a:
                self.hrefs.append((a[attr], line))
        if "aria-labelledby" in a:
            for ref in a["aria-labelledby"].split():
                self.labelledby.append((ref, line))
        if tag == "section" and "slide" in a.get("class", "").split():
            self.slides.append(a)
        if tag not in VOID:
            self.stack.append((tag, line))

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        # Self-closing tags (SVG shapes) open and close at once.
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1][0] == tag:
            self.stack.pop()

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID:
            return
        line = self.getpos()[0]
        if not self.stack:
            self.errors.append(f"line {line}: </{tag}> with no open tag")
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
            return
        # p and li may close implicitly; drop them before reporting a mismatch.
        while self.stack and self.stack[-1][0] in ("p", "li", "dt", "dd") and self.stack[-1][0] != tag:
            self.stack.pop()
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            open_tag = self.stack[-1] if self.stack else ("none", 0)
            self.errors.append(f"line {line}: </{tag}> does not match <{open_tag[0]}> from line {open_tag[1]}")


def source_urls() -> set[str]:
    urls: set[str] = set()
    for raw in (ROOT / "raw").glob("*.md"):
        m = re.search(r"^url:\s*(\S+)", raw.read_text(encoding="utf-8"), re.M)
        if m is not None:
            urls.add(m.group(1))
    return urls


def planned_slide_count() -> int | None:
    plan = ROOT / "pages" / "build" / "slide-plan.md"
    if not plan.exists():
        return None
    text = plan.read_text(encoding="utf-8")
    section = re.search(r"^## Slides\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if section is None:
        return None
    rows = re.findall(r"^\|\s*(\d+)\s*\|", section.group(1), re.M)
    return len(rows)


# Owner is the OWNER placeholder or a GitHub account name.
WIKI_BASE_RE = re.compile(r"https://github\.com/(OWNER|[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?)/llm-wiki/blob/main/wiki/")

def main() -> int:
    deck = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "pages" / "index.html"
    html = deck.read_text(encoding="utf-8")
    p = DeckParser()
    p.feed(html)
    p.close()
    results: dict[str, list[str]] = {}

    parse = list(p.errors)
    parse += [f"line {line}: <{tag}> never closed" for tag, line in p.stack if tag not in ("p", "li", "dt", "dd")]
    if p.lang != "en":
        parse.append(f'<html lang> is "{p.lang}", expected "en"')
    results["html-parse"] = parse

    base_match = re.search(r'const\s+WIKI_BASE\s*=\s*"([^"]+)"', html)
    wiki_base = base_match.group(1) if base_match is not None else None
    owner = []
    if wiki_base is None:
        owner.append("WIKI_BASE constant not found")
    else:
        m = WIKI_BASE_RE.fullmatch(wiki_base)
        if m is None:
            owner.append(f"WIKI_BASE is not https://github.com/<owner>/llm-wiki/blob/main/wiki/: {wiki_base}")
        else:
            repo = f"{m.group(1)}/llm-wiki"
            if html.count(repo) != 1:
                owner.append(f"{repo} appears {html.count(repo)} times; expected 1")
    results["wiki-base"] = owner

    allowed = source_urls()
    external = []
    for url in URL_RE.findall(html):
        url = url.replace("&amp;", "&")
        if wiki_base is not None and url.startswith(wiki_base):
            continue
        if url in allowed:
            continue
        external.append(url)
    results["external-url"] = external

    n = len(p.slides)
    links = []
    for href, line in p.hrefs:
        if not href.startswith("#"):
            continue
        frag = href[1:]
        if frag.isdigit():
            if not 1 <= int(frag) <= n:
                links.append(f"line {line}: {href} is not a slide number (1-{n})")
        elif frag not in p.ids:
            links.append(f"line {line}: {href} has no matching id")
    results["in-page-link"] = links

    ids = [f"line {line}: aria-labelledby '{ref}' has no matching id" for ref, line in p.labelledby if ref not in p.ids]
    ids += [f"id '{k}' used {v} times" for k, v in p.ids.items() if v > 1]
    results["ids"] = ids

    wiki = []
    for i, s in enumerate(p.slides, 1):
        pages = s.get("data-wiki", "").split()
        if not pages:
            wiki.append(f"slide {i}: no data-wiki pages")
        for page in pages:
            if not (ROOT / "wiki" / f"{page}.md").exists():
                wiki.append(f"slide {i}: wiki page {page} does not exist")
    results["wiki-footer"] = wiki

    planned = planned_slide_count()
    count = []
    if planned is None:
        count.append("slide plan not found or has no '## Slides' table")
    elif planned != n:
        count.append(f"deck has {n} slides, plan has {planned}")
    results["slide-count"] = count

    print(f"Deck: {deck}")
    print(f"Slides: {n}; planned: {planned}; in-page links: {sum(1 for h, _ in p.hrefs if h.startswith('#'))}; "
          f"external links: {sum(1 for h, _ in p.hrefs if h.startswith('http'))}")
    total = 0
    for k, v in results.items():
        total += len(v)
        print(f"== {k}: {'OK' if not v else len(v)}")
        for x in v:
            print("  ", x)
    print("TOTAL", total)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
