# LLM Wiki: Networking 101

An LLM-maintained wiki about computer networking for complete beginners,
and a teaching HTML slide deck, "Networking 101", that is built only from that wiki.
The assignment is in `TASK.md` (in Chinese).

## Layout

```
AGENTS.md          Schema and procedures for any agent that maintains the wiki or builds the deck.
TASK.md            Course assignment.
raw/               Layer 1: one extract per source (36 sources). Immutable after ingest.
wiki/              Layer 2: pages maintained by the agent.
  index.md         Catalog of every page.
  log.md           Append-only activity log (scope, ingest, lint, fix, query, build, check).
  overview.md      Beginner overview and deck outline.
  sources/         One summary page per source (36).
  concepts/        One page per concept (14).
  troubleshooting/ Method, tools and common issues (3).
pages/             The published site.
  index.html       The deck: one self-contained file, 31 slides.
  build/           Slide plan and check record for the deck.
tools/
  lint_wiki.py     Wiki lint: links, orphans, frontmatter, citations, "Used by" lists.
  lint_allowlist.txt  Known lint false positives (framing lines).
  check_deck.py    Technical deck check: HTML, URLs, links, ids, wiki footers, slide count.
.github/workflows/pages.yml  Runs both tools, then deploys pages/ to GitHub Pages.
```

## View the deck locally

The deck has no external dependencies. Open `pages/index.html` in a browser, or serve it:

```
python -m http.server 8000 --directory pages
```

Then open <http://localhost:8000/>. Use the arrow keys, Page Up/Down, Space, Home/End or the buttons.

## Run the tools

From the project root (Python 3, standard library only; tested with 3.12):

```
python tools/lint_wiki.py
python tools/check_deck.py
```

Each tool prints its findings by type and exits with code 0 when there are none, 1 otherwise.

## Publish

1. Create the GitHub repository `llm-wiki` and push this repository to it:
   ```
   git remote add origin https://github.com/<owner>/llm-wiki.git
   git push -u origin main
   ```
2. In the repository, open Settings > Pages and set Source to "GitHub Actions".
3. In `pages/index.html`, replace `OWNER` in `WIKI_BASE` with your GitHub account name.
   Commit and push. The slide footers then link to the wiki pages on GitHub.

The workflow runs the lint and the deck check first. If either fails, the deploy does not run.
The deck is then at `https://<owner>.github.io/llm-wiki/`.
