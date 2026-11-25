# Slide plan: Networking 101

Source of every fact: the wiki in `wiki/`. Each slide lists the wiki pages it uses.
These pages appear in the slide footer ("Wiki: ...").
Audience: complete beginners. Limit: about 6 bullets or 60 words of body per slide
(the check flags more than 65 words or more than 6 list items).
Reference slides (glossary, sources) are lists to look things up. They may be longer and may scroll.

## Query step

1. Read `wiki/index.md` and `wiki/overview.md`.
2. Read all 14 concept pages and all 3 troubleshooting pages.
3. Took the overview outline (about 20 slides) and extended it with the required topics:
   packets, home network diagram, MAC/ARP, things in the middle, the ladder checks,
   other methods, recap quiz, glossary and sources.
4. Known gaps (not filled): no macOS command to list connections; no WPA3 coverage.
   No Linux command to release or renew a DHCP lease is in the wiki, so the deck shows
   only the Windows form for that action.

## Changes after check round 1

- The web request slide had 10 steps. It is now two slides (17 and 18).
- The tools slides now come before "How to check each rung", so each command is explained before it is used.
- The sources slide lists 36 sources (the first plan said 37 by mistake).

## Slides

| # | Title | Key points | Wiki pages |
|---|---|---|---|
| 1 | Networking 101 | Course title; how to move through the deck | overview |
| 2 | What you will learn | Four parts plus quiz, glossary, sources; links to slides | overview |
| 3 | What is a network? | Connects devices to exchange data; hosts; protocol = agreed rules; cables or wireless; names vs addresses | concepts/network-basics |
| 4 | Small and large networks | PAN, LAN, WAN, Internet; ISPs; Internet vs Web | concepts/network-basics |
| 5 | Data travels in packets | Packet-switched; header + payload; out of order and rebuilt; lost packet resent | concepts/network-basics |
| 6 | The boxes that build a network | NIC, switch, router, access point, modem, firewall | concepts/network-devices |
| 7 | A home network (diagram) | Topology SVG; one home box = switch + router + modem, often an access point | concepts/network-devices, concepts/wifi-vs-ethernet |
| 8 | Wi-Fi vs Ethernet | Errors, speed, range; 2.4 vs 5 GHz; what weakens Wi-Fi; test with a cable | concepts/wifi-vs-ethernet |
| 9 | IP addresses | Like a street address; routers use them; no shared address on one network; IPv4 and 4.3 billion; IPv6 in brief | concepts/ip-addressing |
| 10 | Private, public and NAT | RFC 1918 ranges; not on the public Internet; one public address per home; NAT; loopback | concepts/ip-addressing, concepts/nat |
| 11 | Subnet mask and default gateway | Network part and host part; mask example; /24; local vs remote; gateway = home router | concepts/subnet-mask-and-default-gateway |
| 12 | MAC addresses and ARP | Hardware address; IP vs MAC; ARP request and reply | concepts/mac-addresses-and-arp |
| 13 | DHCP: automatic setup | What it hands out; DORA; lease; 169.254 fallback | concepts/dhcp, concepts/ip-addressing |
| 14 | DNS: names to addresses | Phone book; resolver; root, TLD, domain server; TTL | concepts/dns |
| 15 | Ports, TCP and UDP | Port finds the program; common ports; TCP vs UDP; teaching aid (labeled) | concepts/ports-tcp-udp |
| 16 | Layers, kept simple (diagram) | Layer stack SVG OSI 7 vs TCP/IP 4; encapsulation; layers give troubleshooting order | concepts/layered-models |
| 17 | A web request, part 1 (diagram) | Path SVG; steps 0-4: DHCP, DNS, gateway, ARP, TCP 443 | concepts/web-request-journey |
| 18 | A web request, part 2 (diagram) | Path SVG; steps 5-9: NAT, ISP routers, HTTP GET, 200 OK, rebuild | concepts/web-request-journey |
| 19 | Things in the middle | Proxy; VPN and split tunneling; captive portal and HTTPS | concepts/proxy-and-vpn, concepts/captive-portal |
| 20 | Troubleshooting: climb the ladder (diagram) | Ladder SVG of 7 rungs; start at the bottom; stop at the first failed rung | troubleshooting/bottom-up-method |
| 21 | Tools 1: settings and ping | Windows / Linux / macOS table; ping output meaning; IP works but name fails | troubleshooting/tools |
| 22 | Tools 2: path, names, connections | tracert/traceroute; nslookup/dig; netstat/ss; macOS gap shown as "Not covered by current sources" | troubleshooting/tools |
| 23 | How to check each rung | One check per rung, Windows and Linux commands | troubleshooting/bottom-up-method |
| 24 | Other methods and good habits | Top-down; divide-and-conquer; spot-the-differences; move-the-problem; habits | troubleshooting/bottom-up-method |
| 25 | Common issues 1 to 3 | No connection; weak Wi-Fi; 169.254 address | troubleshooting/common-issues |
| 26 | Common issues 4 to 6 | DNS failure; IP conflict; gateway not reachable | troubleshooting/common-issues |
| 27 | Common issues 7 to 9 | Slow network; captive portal; proxy or VPN | troubleshooting/common-issues |
| 28 | Recap quiz | 6 questions with hidden answers (details/summary) | concepts/network-devices, concepts/dhcp, concepts/dns, concepts/ports-tcp-udp, troubleshooting/bottom-up-method |
| 29 | Glossary A to I | Short definitions | several concept pages |
| 30 | Glossary L to W | Short definitions | several concept pages |
| 31 | Sources | The 36 sources the wiki cites, with URLs; known wiki gaps | index |

Slide count: 31.

## Required topics and where they are

| Topic | Slides |
|---|---|
| What a network is | 3, 4, 5 |
| Devices | 6, 7, 8 |
| IP addresses | 9, 10, 11 |
| DHCP | 13 |
| DNS | 14 |
| Ports and TCP/UDP | 15 |
| Layers (simple) | 16 |
| Journey of a web request | 17, 18 |
| Troubleshooting method | 20, 23, 24 |
| Tools | 21, 22 |
| Common issues and remedies | 25, 26, 27 |
| Recap quiz | 28 |
| Glossary | 29, 30 |
| Sources | 31 |

## Diagrams

- Slide 7: home network topology.
- Slide 16: layer stack (OSI next to TCP/IP).
- Slides 17 and 18: web request journey.
- Slide 20: troubleshooting ladder.
