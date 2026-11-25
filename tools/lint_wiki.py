"""Lint the LLM wiki: links, orphans, frontmatter, citations, source back-links.

Usage (from the project root): python tools/lint_wiki.py [project-root]
The project root defaults to the parent folder of tools/.
tools/lint_allowlist.txt lists known false positives, one "<page>: <line>" per line.
Exit code 0 when no findings remain after the allowlist, 1 otherwise.
"""
from __future__ import annotations

import pathlib
import re
import sys
from collections import defaultdict

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "wiki"
RAW = ROOT / "raw"
LINK = re.compile(r"\[\[([^\]|]+)\]\]")
pages = {str(p.relative_to(W)).replace("\\", "/")[:-3]: p.read_text(encoding="utf-8") for p in W.rglob("*.md")}
findings: defaultdict[str, list[str]] = defaultdict(list)
ALLOW_FILE = pathlib.Path(__file__).resolve().parent / "lint_allowlist.txt"
allow = {line.strip() for line in ALLOW_FILE.read_text(encoding="utf-8").splitlines()
         if line.strip() and not line.startswith("#")} if ALLOW_FILE.exists() else set()
allowed_hits: set[str] = set()


def fm(text: str) -> dict[str, str] | None:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m is None:
        return None
    return {k.strip(): v.strip() for k, _, v in (line.partition(":") for line in m.group(1).splitlines())}


def page_type(text: str) -> str | None:
    f = fm(text)
    return f.get("type") if f is not None else None


inbound: defaultdict[str, set[str]] = defaultdict(set)
for name, text in pages.items():
    f = fm(text)
    if f is None:
        findings["frontmatter"].append(f"{name}: missing or malformed frontmatter block")
        continue
    missing = [k for k in ("title", "type", "sources", "updated") if k not in f]
    if missing:
        findings["frontmatter"].append(f"{name}: missing frontmatter field(s) {', '.join(missing)}")
        continue
    for target in LINK.findall(text):
        if target not in pages:
            findings["broken-link"].append(f"{name} -> [[{target}]]")
        elif target != name:
            inbound[target].add(name)
    declared = set(re.findall(r"[a-z0-9-]+", f["sources"].strip("[]")))
    for s in declared:
        if not (RAW / f"{s}.md").exists():
            findings["frontmatter"].append(f"{name}: sources lists unknown slug {s}")
    if f["type"] in ("concept", "troubleshooting", "overview"):
        cited = set(re.findall(r"\[\[sources/([a-z0-9-]+)\]\]", text))
        for s in cited - declared:
            findings["sources-mismatch"].append(f"{name}: cites {s} but frontmatter omits it")
        for s in declared - cited:
            findings["sources-mismatch"].append(f"{name}: frontmatter lists {s} but body never cites it")
        body = text.split("---", 2)[2]
        section = ""
        for line in body.splitlines():
            if line.startswith("#"):
                section = line
                continue
            s = line.strip()
            if not s or "Related" in section or "outline" in section.lower():
                continue
            if s.startswith("|---") or s.startswith("| #") or s.startswith("| Type") or s.startswith("| Device") \
               or s.startswith("| Range") or s.startswith("| Address") or s.startswith("| Record") or s.startswith("| Port") \
               or s.startswith("| |") or s.startswith("| Task") or s.startswith("| TCP/IP") or s.startswith("| Code") \
               or s.startswith("| Step") or s.startswith("| Part"):
                continue  # table header rows
            if re.fullmatch(r"(\d+\. |- )?\[\[[^\]]+\]\]( - .*| and .*)?", s):
                continue  # pure navigation line
            if "[[sources/" not in s:
                if f"{name}: {s}" in allow:
                    allowed_hits.add(f"{name}: {s}")
                    continue
                findings["uncited"].append(f"{name}: {s[:110]}")
    if f["type"] == "source":
        used = set(LINK.findall(text.split("## Used by", 1)[1])) if "## Used by" in text else set()
        slug = name.split("/", 1)[1]
        citing = {n for n, t in pages.items()
                  if f"[[sources/{slug}]]" in t and page_type(t) in ("concept", "troubleshooting", "overview")}
        for n in citing - used:
            findings["source-backlink"].append(f"{name}: cited by {n} but 'Used by' omits it")
        for n in used - citing:
            findings["source-backlink"].append(f"{name}: 'Used by' lists {n} but that page never cites it")

for name in pages:
    if name != "index" and not inbound[name]:
        findings["orphan"].append(name)

for k, v in findings.items():
    print(f"== {k}: {len(v)}")
    for x in v:
        print("  ", x)
total = sum(len(v) for v in findings.values())
print(f"Allowlisted: {len(allowed_hits)}")
for x in sorted(allow - allowed_hits):
    print(f"   note: unused allowlist entry: {x[:110]}")
print("TOTAL", total)
sys.exit(1 if total else 0)
