# Check log: Networking 101 deck

Deck: `pages/index.html`. Plan: `pages/build/slide-plan.md`. Date: 2026-11-25.

## Method

- **Fact check (4a):** each claim on each slide was compared with the wiki page in the slide footer.
  Each claim is marked supported, unsupported or distorted. Reference slides were checked too.
- **Beginner check (4b):** a word counter (visible body text; no title, no SVG, no footer,
  no hidden quiz answers) and a manual read for jargon used before it is explained.
  Limit: more than 65 words or more than 6 list items is "text-heavy".
  The glossary and sources slides are reference slides and are exempt from the limit.
- **Coverage check (4c):** each required topic from the task was matched to a slide.
- **Technical check (4d):** `python tools/check_deck.py` (HTML parse, external URLs, in-page links,
  ids, wiki footer pages, OWNER placeholder, slide count against the plan), plus headless Edge
  screenshots.

Slide numbers in round 1 are the numbers of the first draft (30 slides).
From round 2 on, slide numbers are the numbers of the final deck (31 slides).

## Round 1 (first draft, 30 slides)

Claims checked: 177 on slides 3-29, plus 36 source URLs on slide 30.

| # | Type | Slide | Finding | Fix |
|---|---|---|---|---|
| 1 | Fact: distorted | 5 | "Data is split into packets" drops the wiki's "most modern networks". | Now "In most modern networks, data travels in small pieces called packets." |
| 2 | Fact: distorted | 8 | Microwave interference stated for Wi-Fi in general; the wiki says 2.4 GHz. | Now "(on 2.4 GHz) microwave ovens". |
| 3 | Fact: distorted | 9 | "Each address must be unique" with no scope; the wiki says unique within an internet, and private addresses repeat across homes. | Now "Two devices on the same network must not share an address." |
| 4 | Fact: distorted | 12 | "ARP finds the MAC address for an IP address"; the wiki says IPv4 (IPv6 uses NDP). | Now "for an IPv4 address". |
| 5 | Fact: distorted | 13 | "The device gives itself 169.254.x.x"; the wiki says "can". | Now "An IPv4 device can give itself". |
| 6 | Fact: distorted | 16 | Diagram: the TCP/IP Link box covered all of OSI layer 1; the wiki says "2 (and part of 1)". | Link box shortened to cover layer 2 and part of layer 1. |
| 7 | Fact: distorted | 18 | VPN: "Often all traffic goes through the VPN server"; the wiki ties this to the absence of split tunneling. | Rewritten with "Without split tunneling". |
| 8 | Fact: distorted | 18 | Captive portal: HTTPS pages "fail"; the wiki says "can fail". | Now "can fail". |
| 9 | Fact: unsupported | 22 | ping sends "small" test messages; no wiki page gives a size. | "small" removed. |
| 10 | Fact: unsupported | 29 | Glossary: UDP is "quick"; this comes from the teaching aid, not a source. | Now "no connection, no guarantee"; TCP "connection, resends lost data". |
| 11 | Beginner: text-heavy | 4 | 72 words. | Table cells and bullets shortened (60). |
| 12 | Beginner: text-heavy | 8 | 75 words. | Mobility row and one sentence removed (55). |
| 13 | Beginner: text-heavy | 9 | 68 words, 6 bullets. | Dual-stack bullet removed (52). |
| 14 | Beginner: text-heavy | 10 | 72 words. | Inbound-connection bullet removed (51). |
| 15 | Beginner: text-heavy | 12 | 76 words. | ARP cache and manufacturer details removed (56). |
| 16 | Beginner: text-heavy | 13 | 80 words. | Renewal timing and static/dynamic bullet removed (54). |
| 17 | Beginner: text-heavy | 14 | 73 words. | Cache bullet shortened (60). |
| 18 | Beginner: text-heavy | 15 | 88 words. | Port range and SSH removed (73, then rounds 2 and 3). |
| 19 | Beginner: text-heavy | 17 | 10 list items (web request steps). | Split into two slides: steps 0-4 and 5-9. |
| 20 | Beginner: text-heavy | 20 | 75 words. | Table cells shortened (57). |
| 21 | Beginner: text-heavy | 21 | 7 list items. | Habits merged into one item (5 items). |
| 22 | Beginner: jargon | 2 | Agenda used "DHCP" and "DNS" before they are explained. | Plain words: "automatic setup", "names". |
| 23 | Beginner: jargon | 4 | "routers" used before slide 6 explains it. | Sentence rewritten without "routers". |
| 24 | Beginner: jargon | 8 | "2.4 GHz band" not explained. | Now "Wi-Fi uses radio frequency bands." |
| 25 | Beginner: jargon | 15 | "SSH" not explained. | SSH removed. |
| 26 | Beginner: jargon | 16 | Diagram labels "Session" and "Presentation" not explained. | Caption added from the wiki's layer jobs. |
| 27 | Beginner: jargon | 17 | "200 OK" not explained. | Now "200 OK" (success). |
| 28 | Beginner: jargon | 18 | "encrypted" not explained. | Now "Encryption keeps it private." |
| 29 | Beginner: jargon | 20 | `ping`, `tracert`, `nslookup` used before the tools slides. | Tools slides moved before "How to check each rung". |
| 30 | Beginner: jargon | 22 | "round-trip time" not explained. | Now "round-trip time (there and back)". |
| 31 | Beginner: jargon | 24 | "channel" not explained anywhere in the deck. | Remedy now "Try the other band." |
| 32 | Beginner: jargon | 25 | `ipconfig /flushdns` with no explanation. | Now "clears stored DNS answers". |
| 33 | Technical: visual | all | Horizontal scrollbar on every slide. The slide-in `translate` overflows `main`. | `main { overflow: hidden; }`. |
| 34 | Technical: plan | plan | Plan said 37 sources; the wiki and the deck have 36. | Plan corrected. |
| 35 | Technical: checker false positive | 30 | 3 Wikipedia URLs with parentheses were cut at ")" by the checker regex and reported as external. | Checker regex fixed. The deck was correct. |

Other notes from round 1:

- Coverage: every required topic is present. 0 findings.
- Screenshots at 1280x800 (slides 7, 16, 22) and 390x844 (slide 19). Text looked faded because the
  capture ran during the 0.25 s entry animation. Later captures use `--virtual-time-budget=3000`.
  Headless Edge does not shrink below about 500 px, so mobile width is tested in a 360 px iframe harness.

Counts: fact 10 (distorted 8, unsupported 2); beginner 22 (text-heavy 11, jargon 11);
coverage 0; technical 5 (visual 1, plan 1, checker false positive 3). Real deck or plan problems: 32.

## Round 2 (re-check of the changed slides; full technical check; 31 slides)

| # | Type | Slide | Finding | Fix |
|---|---|---|---|---|
| 1 | Fact: distorted | 19 | The round 1 VPN fix dropped the wiki's "generally". | Now "traffic generally goes through the VPN server". |
| 2 | Beginner: jargon | 21 | The round 1 fix for "small" added "ICMP echo requests" with no explanation. | Parenthesis removed. |
| 3 | Beginner: text-heavy | 11 | 66 words. | Last bullet shortened. |
| 4 | Beginner: text-heavy | 15 | 73 words (the teaching aid is about 33 of them and must stay). | Two bullets shortened. |
| 5 | Beginner: text-heavy | 21 | 69 words. | ping bullet shortened. |

- Technical: `check_deck.py` TOTAL 0. Screenshots: slide 16 (light), slide 17 (dark), and slides 20, 21, 26
  at 360 px. No horizontal scrollbar, colors correct in both themes, no clipping at 360 px.
- Coverage: 0 findings.
- Counts: fact 1 (distorted 1); beginner 4 (text-heavy 3, jargon 1); coverage 0; technical 0.
- Two of the five findings were introduced by round 1 fixes.

## Round 3 (re-check of slides 11, 15, 19, 21)

| # | Type | Slide | Finding | Fix |
|---|---|---|---|---|
| 1 | Beginner: text-heavy | 15 | Still 67 words. | "A port number finds the program." (64) |
| 2 | Beginner: text-heavy | 21 | Still 66 words. | Table row label "Reach a host" (65) |

- Fact check of the changed text: 0 findings. Technical: TOTAL 0. Coverage: 0.
- Counts: fact 0; beginner 2 (text-heavy 2); coverage 0; technical 0.

## Final verification (after the round 3 fixes)

- Word counter: no content slide over 65 words or 6 list items. Highest: slide 21 (65), slides 6 and 16 (65).
- Fact check of slides 15 and 21: 0 findings.
- `check_deck.py`: TOTAL 0. Screenshot of slide 15 (light): the teaching aid label shows.
- Open problems: none.

## Summary

| Round | Fact | Beginner | Coverage | Technical | Total |
|---|---|---|---|---|---|
| 1 | 10 | 22 | 0 | 5 (3 checker false positives) | 37 |
| 2 | 1 | 4 | 0 | 0 | 5 |
| 3 | 0 | 2 | 0 | 0 | 2 |
| Final | 0 | 0 | 0 | 0 | 0 |

- The beginner check found the most problems (28 of 44).
- Most problems began at the draft step (step 3): text was too long, and qualifiers from the wiki
  ("most", "can", "generally", "on 2.4 GHz", "IPv4") were dropped when sentences were shortened.
- One problem began at the plan step (step 2): the wrong source count.
- Two problems began at a regeneration step: round 1 fixes added a distortion and a jargon term.
