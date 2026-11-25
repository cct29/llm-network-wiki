---
title: Log
type: log
sources: []
updated: 2026-11-25
---
# Log

Append-only. Newest entries at the bottom. Format: `## [date] operation | subject`.

## [2026-11-25] scope | Deck scope and wiki plan (discussion step)

- The user chose a one-shot run. There was no live discussion. This entry records the scope decisions in its place.
- Product: a beginner slide deck "Networking 101". A later agent builds it only from this wiki.
- Audience: complete beginners to computer networking. Use plain words. Explain every term at first use.
- Deck scope: (1) what a network is, (2) core concepts, (3) how to troubleshoot a network, (4) common issues and remedies.
- In scope: LAN/WAN/Internet; NIC, switch, router, access point, modem; IPv4, IPv6 in brief, private vs public, subnet mask, default gateway, NAT; DHCP; DNS; ports, TCP and UDP; OSI and TCP/IP kept simple; Wi-Fi vs Ethernet; the journey of a web request; proxy, VPN and captive portals as far as they cause common issues.
- Troubleshooting scope: a bottom-up method; tools ipconfig/ip, ping, tracert/traceroute, nslookup/dig, netstat/ss in Windows and Linux/macOS forms; nine common issues with symptom, cause, check and remedy.
- Out of scope: routing protocols, VLANs, subnet arithmetic beyond /24, enterprise Wi-Fi design, network security beyond basics, packet capture.
- Sources: authoritative public pages (IETF RFC, MDN, Microsoft Learn, Cisco, man7.org, Wikipedia). Target at least 6; the assignment minimum is 5.
- Language: English. Citation by source slug on every factual claim.

## [2026-11-25] error | Fetch failures and replacements

- Cloudflare "What is the OSI model?" (cloudflare.com/learning/ddos/glossary/open-systems-interconnection-model-osi/) returned HTTP 403. Replaced by `wikipedia-osi-model`.
- Cloudflare "What is DNS?" (cloudflare.com/learning/dns/what-is-dns/) returned HTTP 403. Replaced by `wikipedia-dns`.
- Microsoft Learn "TCP/IP troubleshooting guidance" (learn.microsoft.com/en-us/troubleshoot/windows-server/networking/tcpip-troubleshooting-guidance) returned HTTP 404. Replaced by `ms-tcpip-connectivity`.
- Several Wikipedia pages are longer than one fetch (100000 characters). Only the first part was read, except `wikipedia-computer-network` (two parts read). The raw files record this.

## [2026-11-25] ingest | How does the Internet work?

- Source: MDN Web Docs (Mozilla), <https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/How_does_the_Internet_work>.
- Created `raw/mdn-how-internet-works.md` and [[sources/mdn-how-internet-works]].
- Feeds: [[concepts/network-basics]], [[concepts/network-devices]], [[concepts/ip-addressing]], [[concepts/mac-addresses-and-arp]], [[concepts/wifi-vs-ethernet]].

## [2026-11-25] ingest | RFC 1180 - A TCP/IP Tutorial

- Source: RFC Editor (IETF), <https://www.rfc-editor.org/rfc/rfc1180.html>.
- Created `raw/rfc1180-tcpip-tutorial.md` and [[sources/rfc1180-tcpip-tutorial]].
- Feeds: [[concepts/layered-models]], [[concepts/ip-addressing]], [[concepts/mac-addresses-and-arp]], [[concepts/subnet-mask-and-default-gateway]], [[concepts/ports-tcp-udp]].

## [2026-11-25] ingest | TCP/IP connectivity issues troubleshooting

- Source: Microsoft Learn, <https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/tcp-ip-connectivity-issues-troubleshooting>.
- Created `raw/ms-tcpip-connectivity.md` and [[sources/ms-tcpip-connectivity]].
- Feeds: [[concepts/ports-tcp-udp]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | Link-local address

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Link-local_address>.
- Created `raw/wikipedia-link-local-address.md` and [[sources/wikipedia-link-local-address]].
- Feeds: [[concepts/ip-addressing]], [[concepts/dhcp]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | Internet protocol suite

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Internet_protocol_suite>.
- Created `raw/wikipedia-internet-protocol-suite.md` and [[sources/wikipedia-internet-protocol-suite]].
- Feeds: [[concepts/layered-models]], [[concepts/ports-tcp-udp]].

## [2026-11-25] ingest | Networking Basics - What You Need to Know

- Source: Cisco, <https://www.cisco.com/c/en/us/solutions/small-business/resource-center/networking/networking-basics.html>.
- Created `raw/cisco-networking-basics.md` and [[sources/cisco-networking-basics]].
- Feeds: [[concepts/network-basics]], [[concepts/network-devices]].

## [2026-11-25] ingest | Dynamic Host Configuration Protocol

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol>.
- Created `raw/wikipedia-dhcp.md` and [[sources/wikipedia-dhcp]].
- Feeds: [[concepts/dhcp]], [[concepts/subnet-mask-and-default-gateway]], [[concepts/ports-tcp-udp]].

## [2026-11-25] ingest | Private network

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Private_network>.
- Created `raw/wikipedia-private-network.md` and [[sources/wikipedia-private-network]].
- Feeds: [[concepts/ip-addressing]], [[concepts/nat]].

## [2026-11-25] ingest | Computer network

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Computer_network>.
- Created `raw/wikipedia-computer-network.md` and [[sources/wikipedia-computer-network]].
- Feeds: [[concepts/network-basics]], [[concepts/network-devices]], [[concepts/wifi-vs-ethernet]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | ipconfig

- Source: Microsoft Learn, <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig>.
- Created `raw/ms-ipconfig.md` and [[sources/ms-ipconfig]].
- Feeds: [[troubleshooting/tools]], [[concepts/dhcp]], [[concepts/dns]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | ping

- Source: Microsoft Learn, <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping>.
- Created `raw/ms-ping.md` and [[sources/ms-ping]].
- Feeds: [[troubleshooting/tools]], [[troubleshooting/common-issues]], [[troubleshooting/bottom-up-method]].

## [2026-11-25] ingest | tracert

- Source: Microsoft Learn, <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracert>.
- Created `raw/ms-tracert.md` and [[sources/ms-tracert]].
- Feeds: [[troubleshooting/tools]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | nslookup

- Source: Microsoft Learn, <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup>.
- Created `raw/ms-nslookup.md` and [[sources/ms-nslookup]].
- Feeds: [[troubleshooting/tools]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | netstat

- Source: Microsoft Learn, <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat>.
- Created `raw/ms-netstat.md` and [[sources/ms-netstat]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] ingest | ip(8) - Linux manual page

- Source: man7.org (Linux man-pages project), <https://man7.org/linux/man-pages/man8/ip.8.html>.
- Created `raw/man7-ip.md` and [[sources/man7-ip]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] ingest | ss(8) - Linux manual page

- Source: man7.org (Linux man-pages project), <https://man7.org/linux/man-pages/man8/ss.8.html>.
- Created `raw/man7-ss.md` and [[sources/man7-ss]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] ingest | Domain Name System

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Domain_Name_System>.
- Created `raw/wikipedia-dns.md` and [[sources/wikipedia-dns]].
- Feeds: [[concepts/dns]], [[concepts/ports-tcp-udp]].

## [2026-11-25] ingest | Network address translation

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Network_address_translation>.
- Created `raw/wikipedia-nat.md` and [[sources/wikipedia-nat]].
- Feeds: [[concepts/nat]], [[concepts/web-request-journey]].

## [2026-11-25] ingest | Captive portal

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Captive_portal>.
- Created `raw/wikipedia-captive-portal.md` and [[sources/wikipedia-captive-portal]].
- Feeds: [[concepts/captive-portal]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | Wi-Fi

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Wi-Fi>.
- Created `raw/wikipedia-wifi.md` and [[sources/wikipedia-wifi]].
- Feeds: [[concepts/wifi-vs-ethernet]], [[concepts/network-devices]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | How the web works

- Source: MDN Web Docs (Mozilla), <https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works>.
- Created `raw/mdn-how-the-web-works.md` and [[sources/mdn-how-the-web-works]].
- Feeds: [[concepts/web-request-journey]], [[concepts/dns]], [[concepts/network-basics]].

## [2026-11-25] ingest | IPv6

- Source: Wikipedia, <https://en.wikipedia.org/wiki/IPv6>.
- Created `raw/wikipedia-ipv6.md` and [[sources/wikipedia-ipv6]].
- Feeds: [[concepts/ip-addressing]], [[concepts/dhcp]].

## [2026-11-25] ingest | Subnet

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Subnet>.
- Created `raw/wikipedia-subnet.md` and [[sources/wikipedia-subnet]].
- Feeds: [[concepts/subnet-mask-and-default-gateway]], [[concepts/ip-addressing]].

## [2026-11-25] ingest | Port (computer networking)

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Port_(computer_networking)>.
- Created `raw/wikipedia-port.md` and [[sources/wikipedia-port]].
- Feeds: [[concepts/ports-tcp-udp]], [[concepts/web-request-journey]].

## [2026-11-25] ingest | Fix Wi-Fi connection issues in Windows

- Source: Microsoft Support, <https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c>.
- Created `raw/ms-support-fix-wifi.md` and [[sources/ms-support-fix-wifi]].
- Feeds: [[troubleshooting/common-issues]], [[troubleshooting/bottom-up-method]], [[troubleshooting/tools]].

## [2026-11-25] ingest | OSI model

- Source: Wikipedia, <https://en.wikipedia.org/wiki/OSI_model>.
- Created `raw/wikipedia-osi-model.md` and [[sources/wikipedia-osi-model]].
- Feeds: [[concepts/layered-models]], [[troubleshooting/bottom-up-method]].

## [2026-11-25] ingest | Traceroute

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Traceroute>.
- Created `raw/wikipedia-traceroute.md` and [[sources/wikipedia-traceroute]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] ingest | dig (command)

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Dig_(command)>.
- Created `raw/wikipedia-dig.md` and [[sources/wikipedia-dig]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] ingest | Network Maintenance and Troubleshooting Methods (structured troubleshooting approaches)

- Source: Cisco Press, <https://www.ciscopress.com/articles/article.asp?p=2273070&seqNum=2>.
- Created `raw/ciscopress-troubleshooting-methods.md` and [[sources/ciscopress-troubleshooting-methods]].
- Feeds: [[troubleshooting/bottom-up-method]].

## [2026-11-25] ingest | Address Resolution Protocol

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Address_Resolution_Protocol>.
- Created `raw/wikipedia-arp.md` and [[sources/wikipedia-arp]].
- Feeds: [[concepts/mac-addresses-and-arp]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | Proxy server

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Proxy_server>.
- Created `raw/wikipedia-proxy-server.md` and [[sources/wikipedia-proxy-server]].
- Feeds: [[concepts/proxy-and-vpn]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | Virtual private network

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Virtual_private_network>.
- Created `raw/wikipedia-vpn.md` and [[sources/wikipedia-vpn]].
- Feeds: [[concepts/proxy-and-vpn]], [[troubleshooting/common-issues]].

## [2026-11-25] ingest | Ping (networking utility)

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Ping_(networking_utility)>.
- Created `raw/wikipedia-ping.md` and [[sources/wikipedia-ping]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] ingest | ifconfig

- Source: Wikipedia, <https://en.wikipedia.org/wiki/Ifconfig>.
- Created `raw/wikipedia-ifconfig.md` and [[sources/wikipedia-ifconfig]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] lint | First lint pass over the whole wiki

- Method: an automated check (links, orphans, frontmatter, sources list vs citations, source "Used by" lists, uncited lines), then a manual review of each concept and troubleshooting page against the raw extracts, and a cross-page check of numbers.
- Broken links: 0.
- Orphan pages: 0.
- Frontmatter missing fields: 0.
- Frontmatter `sources:` list does not match body citations: 4 (layered-models x2, web-request-journey x1, wifi-vs-ethernet x1).
- Source page "Used by" list does not match the pages that cite it: 38, over 24 source pages.
- Uncited lines flagged by the check: 23. True findings: 17 (layered-models: 11 table rows cited only by one line under each table; web-request-journey: 4 table rows cited only by one synthesis line; dns: 1; proxy-and-vpn: 1). False positives: 6 framing or navigation lines with no networking fact.
- Unsupported or mislabeled claims (manual review): 7. (1) common-issues names "cafe" for captive portals; the source does not. (2) common-issues says APIPA shows "an empty default gateway"; no source says so. (3) tools says `ip route` shows "the default gateway"; the man page says only "routes". (4) network-basics gives LAN examples "home, office or school". (5) overview gives LAN examples "home or office". (6) dns presents the root-TLD-authoritative order as a direct source fact; it is a synthesis. (7) ports-tcp-udp labels an invented phone-call analogy as a synthesis.
- Contradictions between pages: 0. Checked numbers: 169.254.0.0/16, ports 53/67/68/443, 4.3 billion, 128/32 bits, 254 hosts, 20 m, 30 hops, 30 seconds, 4 s timeout.
- Concept gaps for the deck scope: 4. (1) No source gives the user-visible symptom of an IP address conflict. (2) No source gives the Linux ping default (count and how to stop). (3) No source gives a macOS command to list connections. (4) Wi-Fi security beyond WPA/WPA2 (WPA3) is not covered; the Wi-Fi page was truncated.
- Total true findings: 70 (4 + 38 + 17 + 7 + 4). False positives: 6.

## [2026-11-25] ingest | IP address (Wikipedia)

- Source: Wikipedia, <https://en.wikipedia.org/wiki/IP_address>. Fetched to fill gap (1).
- Created `raw/wikipedia-ip-address.md` and [[sources/wikipedia-ip-address]].
- Feeds: [[troubleshooting/common-issues]], [[concepts/ip-addressing]].

## [2026-11-25] ingest | ping(8) - Linux manual page

- Source: man7.org, <https://man7.org/linux/man-pages/man8/ping.8.html>. Fetched to fill gap (2).
- Created `raw/man7-ping.md` and [[sources/man7-ping]].
- Feeds: [[troubleshooting/tools]].

## [2026-11-25] fix | Concept gaps

- Gap (1): rewrote issue 5 "IP address conflict" in [[troubleshooting/common-issues]] with symptom, cause and remedy from `wikipedia-ip-address`. Added "Static vs dynamic addresses" to [[concepts/ip-addressing]].
- Gap (2): added Linux ping behavior and `ping -c 4` to [[troubleshooting/tools]] from `man7-ping`.
- Gap (3): left open. [[troubleshooting/tools]] says "Not covered by current sources" for macOS connection listing.
- Gap (4): left open. WPA3 is not needed for the beginner deck scope.

## [2026-11-25] fix | Unsupported and mislabeled claims

- Removed "cafe" from the captive-portal heading in [[troubleshooting/common-issues]].
- Replaced "an empty default gateway" with "an address that starts with 169.254" in [[troubleshooting/common-issues]].
- [[troubleshooting/tools]]: `ip route` now "shows the routing table"; the default-route link to the gateway is a marked synthesis with `wikipedia-subnet`.
- [[concepts/network-basics]] and [[overview]]: LAN example is now "a home network", cited to `mdn-how-internet-works`.
- [[concepts/dns]]: lookup order is now marked as a synthesis.
- [[concepts/ports-tcp-udp]]: the analogy is now labeled "Teaching aid (not from a source)".
- AGENTS.md: added rules for per-row table citations, framing lines, and teaching aids.

## [2026-11-25] fix | Uncited lines and frontmatter mismatches

- [[concepts/layered-models]]: added a source cell to every row of both tables; moved the DNS note to a cited bullet; added `wikipedia-dns` and `ciscopress-troubleshooting-methods` to `sources:`.
- [[concepts/web-request-journey]]: added a source cell to every row of the "where it can break" table; added `wikipedia-link-local-address`, `ms-ping`, `ms-tracert` to `sources:`.
- [[concepts/dns]]: cited the ping-by-name pattern to `ms-ping`; added it to `sources:`.
- [[concepts/proxy-and-vpn]]: cited the intro sentence as a synthesis.
- [[concepts/wifi-vs-ethernet]]: added `ms-support-fix-wifi` to `sources:`.

## [2026-11-25] fix | Source back-links

- Rebuilt the "Used by" list of every source page from the pages that cite it. 24 source pages changed.
- Rebuilt [[index]] so it lists the 2 new source pages.

## [2026-11-25] lint | Second lint pass (verification)

- Broken links: 0. Orphans: 0. Frontmatter errors: 0. Sources list mismatches: 0. "Used by" mismatches: 0.
- Uncited lines: 6. All 6 are the known framing or navigation lines (false positives under the AGENTS.md rule).
- Open gaps: macOS connection listing; WPA3. Both are recorded above.

## [2026-11-25] query | Deck outline for "Networking 101"

- Read [[index]], [[overview]], all 14 concept pages and all 3 troubleshooting pages.
- Chose a 31-slide outline from the overview outline. Added slides for packets, a home network diagram, MAC/ARP, things in the middle, the ladder checks, other methods, a recap quiz, a glossary and sources.
- Gaps kept open, not filled from memory: no macOS command to list connections; no WPA3 coverage; no Linux command to release or renew a DHCP lease.
- Saved the plan to `pages/build/slide-plan.md`. It is not a wiki page, so [[index]] did not change.

## [2026-11-25] build | Deck pages/index.html

- Created `pages/index.html`: one self-contained file, 31 slides, inline CSS and JS, no external requests.
- Navigation: arrow keys, Page Up/Down, Space, Home/End, buttons, touch swipe. URL hash per slide (#1 to #31). Progress bar and slide counter.
- Light and dark themes, reduced motion, visible focus, print one slide per page, `lang="en"`.
- Diagrams: home network, layer stack, web request path (two slides), troubleshooting ladder.
- Each slide footer links its wiki pages. The GitHub owner is the `OWNER` placeholder in one constant, `WIKI_BASE`.
- Kept the teaching aid from [[concepts/ports-tcp-udp]] with the label "Teaching aid (not from a source)".
- Added `tools/check_deck.py` (technical deck check) and `tools/lint_wiki.py` (copy of the lint script; runs from the project root; None check for missing frontmatter).

## [2026-11-25] check | Deck check round 1

- Fact: 10 (distorted 8, unsupported 2) of 177 claims.
- Beginner: 22 (text-heavy 11, jargon before explanation 11).
- Coverage: 0.
- Technical: 5 (visual overflow 1, plan source count 1, checker false positives 3).
- Fixed all. Split the web request slide in two. Moved the tools slides before the rung checks. Full record: `pages/build/check-log.md`.

## [2026-11-25] check | Deck check round 2

- Fact: 1 (distorted 1, added by a round 1 fix).
- Beginner: 4 (text-heavy 3, jargon 1 added by a round 1 fix).
- Coverage: 0. Technical: 0.
- Fixed all.

## [2026-11-25] check | Deck check round 3

- Fact: 0. Beginner: 2 (text-heavy 2). Coverage: 0. Technical: 0.
- Fixed both. Final verification: 0 findings in all four checks. No open problems.

## [2026-11-25] lint | Lint run with tools/lint_wiki.py

- Broken links: 0. Orphans: 0. Frontmatter errors: 0. Sources list mismatches: 0. "Used by" mismatches: 0.
- Uncited lines: 6. All 6 are the known framing or navigation lines (false positives).
- No wiki page changed.

## [2026-11-25] fix | Tools and publish gate

- `tools/lint_wiki.py` now exits with code 1 when findings remain. Before, it always exited with code 0.
- Added `tools/lint_allowlist.txt` with the 6 known framing and navigation lines. The lint skips them. Result: 0 findings, exit code 0.
- `tools/check_deck.py` now accepts the `OWNER` placeholder or a real GitHub account name in `WIKI_BASE`. Before, a real name failed the check. The check is renamed from `owner-placeholder` to `wiki-base`.
- `.github/workflows/pages.yml` runs both tools before the deploy. A failure stops the deploy.
- `AGENTS.md` now lists the `build` and `check` operations and the deck build procedure.
- No wiki content page changed.
