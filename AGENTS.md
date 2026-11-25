# LLM Wiki: Networking 101

This repository is an LLM-maintained wiki about computer networking for complete beginners.
Its main consumer is an agent that builds the slide deck "Networking 101" from the wiki alone.
Any coding or writing agent can maintain it. Follow this schema.

## Folder layout

```
TASK.md                 Course assignment. Do not edit.
AGENTS.md               This schema.
raw/<slug>.md           Layer 1. One file per source. Immutable after ingest.
wiki/                   Layer 2. Pages maintained by the agent.
  index.md              Catalog of every page, one line each.
  log.md                Append-only activity log.
  overview.md           Beginner overview and the deck storyline.
  sources/<slug>.md     One summary page per source.
  concepts/<slug>.md    One page per concept.
  troubleshooting/<slug>.md  Method, tools, and common issues.
```

## Slugs

- Use lowercase letters, digits and hyphens.
- A source slug starts with the publisher: `wikipedia-dns`, `ms-ping`, `mdn-how-the-web-works`.
- The raw file and the source page use the same slug.

## Layer 1: raw sources

Each `raw/<slug>.md` file has this frontmatter:

```yaml
---
url: <full URL>
title: <page title>
publisher: <organization>
fetched: YYYY-MM-DD
fetch_status: ok | ok (note) | replaced <old URL> (reason)
---
```

The body is a faithful extract of the key facts, in your own words.
Use only short quotes, in quotation marks. Do not copy full articles. The repository is public.
Record what the source does NOT say when that matters (for example, a truncated page).
Do not change a raw file after ingest, except to correct a transcription error. Log any such correction.

## Layer 2: wiki pages

Every wiki page starts with YAML frontmatter:

```yaml
---
title: <Page title>
type: overview | index | log | source | concept | troubleshooting
sources: [slug-a, slug-b]     # source slugs the page relies on; [] for index and log
updated: YYYY-MM-DD
---
```

Page types:

- `source`: summary of one source. Fields in the body: publisher, URL, fetch date, fetch status, raw path, reliability, summary, "Used by" links.
- `concept`: one networking idea, written for beginners. Sections: plain definition, key points, an analogy when a source gives one, "Related" links.
- `troubleshooting`: method, tool reference, or issue catalog.
- `overview`: the topic in one page, plus a suggested deck outline.
- `index` and `log`: see below.

### Links

- Use `[[folder/slug]]` wiki-links. The path is relative to `wiki/` and has no `.md` extension. Example: `[[concepts/dns]]`.
- Every page must have at least one inbound link from another page. `index.md` counts.
- Every link must resolve to an existing file.

### Citation rule

- Every factual claim on a `concept`, `troubleshooting` or `overview` page cites at least one source.
- Write the citation as a source link at the end of the sentence or bullet: `([[sources/wikipedia-dns]])`.
- Cite only facts the raw extract contains. Do not add facts from memory and attribute them to a source.
- A sentence that combines facts from several sources is a synthesis. Mark it `(synthesis: [[sources/a]], [[sources/b]])`.
- In a table, give each row its own source cell. Do not cite a whole table with one line below it.
- Navigation and framing lines that state no networking fact need no citation. Example: "Details: [[concepts/dns]]."
- An analogy or example that no source gives must be labeled `Teaching aid (not from a source)`. Do not label it as a synthesis.
- When no source supports a needed fact, ingest a new source. If that fails, write "Not covered by current sources" and log a gap.
- Every slug in the `sources:` frontmatter list must appear as a citation in the body, and the reverse.

### index.md

- List every page except `index.md` itself, grouped by type.
- One line per page: `- [[path]] - one-line summary`.

### log.md

- Append only. Never edit or delete old entries.
- Heading format: `## [YYYY-MM-DD] <operation> | <subject>`.
- Operations: `scope`, `ingest`, `query`, `lint`, `fix`, `error`, `build`, `check`.
- Each entry lists the pages created or changed, in short sentences.

## Procedures

### Ingest (one source at a time)

1. Fetch the page. If the fetch fails, log an `error` entry and choose another authoritative source.
2. Write `raw/<slug>.md` with the frontmatter and a faithful extract.
3. Write `wiki/sources/<slug>.md`.
4. Update every affected concept and troubleshooting page. Add citations. Add the slug to their `sources:` list. Update their `updated:` date.
5. If the source contradicts an existing page, keep both claims, cite both, and note the difference.
6. Update `wiki/index.md`.
7. Append an `ingest` entry to `wiki/log.md`.

### Query

1. Read `wiki/index.md` to find the relevant pages.
2. Read those pages. Follow their citations to `raw/` when you need exact wording.
3. Answer with citations to wiki pages or sources.
4. If the answer is reusable (for example, a comparison), save it as a new page, link it from `index.md`, and log a `query` entry.

### Lint

Check the whole wiki for:

1. Claims with no citation on concept, troubleshooting and overview pages.
2. Contradictions between pages.
3. Orphan pages (no inbound link).
4. Broken `[[links]]`.
5. Frontmatter errors: missing fields, or a mismatch between `sources:` and the citations in the body.
6. Concept gaps: topics the deck scope needs but the wiki does not cover.
7. Stale facts: claims that a newer source replaces.

Log one `lint` entry with the findings, counted by type.
Fix each finding and log a `fix` entry for each fix or group of similar fixes.
Repeat the lint until no real findings remain. A concept gap sends a new source into Ingest.

Checks 1, 3, 4 and 5 are automated: `python tools/lint_wiki.py` (exit code 0 means no findings).
A line that the tool flags but that states no networking fact (a framing or navigation line)
goes in `tools/lint_allowlist.txt` as `<page>: <full line>`. Do not allowlist a factual claim.

### Build the deck

The deck is `pages/index.html`. Its only knowledge source is this wiki.

1. Query. Read `wiki/index.md`, then the pages the deck needs. If a needed fact is not in the wiki,
   record a gap. Do not add facts from memory. Log a `query` entry.
2. Plan. Write `pages/build/slide-plan.md`: one table row per slide with its title, key points
   and the wiki pages it uses.
3. Draft. Write the slides from the plan. Each slide footer names its wiki pages.
   Keep the qualifiers of the wiki ("most", "can", "IPv4"). Log a `build` entry.
4. Check. Run four checks and record each finding in `pages/build/check-log.md`:
   - Fact: each claim on a slide matches the wiki page in its footer.
   - Beginner: no slide has more than 65 words or more than 6 list items
     (reference slides are exempt), and no term is used before it is explained.
   - Coverage: each topic in the deck scope has a slide.
   - Technical: `python tools/check_deck.py` exits with code 0.
5. Regenerate. Change only the slides with findings. Then check again.
   Stop after at most 3 regenerate rounds. Record any finding still open as an open problem.
6. Log a `check` entry for each round.

Both tools run in the publish workflow (`.github/workflows/pages.yml`). A failure stops the deploy.

## Deck scope (from the scope decision in log.md)

The wiki must support a beginner deck "Networking 101" with four parts:

1. What a network is.
2. Core concepts.
3. How to troubleshoot a network.
4. Common issues and remedies.
