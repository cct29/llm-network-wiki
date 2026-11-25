---
title: Networking 101 - overview
type: overview
sources: [cisco-networking-basics, wikipedia-computer-network, mdn-how-internet-works, mdn-how-the-web-works, wikipedia-osi-model, ciscopress-troubleshooting-methods, ms-ping]
updated: 2026-11-25
---
# Networking 101 - overview

This page is the entry point for complete beginners and for the agent that builds the "Networking 101" slide deck.

## 1. What is a network?

- A network connects computers, phones, printers and other devices so they can share data ([[sources/cisco-networking-basics]]).
- Networks come in sizes: a LAN covers a limited area, such as a home network; a WAN covers a city or country; the Internet connects networks worldwide ([[sources/wikipedia-computer-network]], [[sources/mdn-how-internet-works]]).
- The Internet is the infrastructure; the Web is one service that runs on it ([[sources/mdn-how-internet-works]]).
- Details: [[concepts/network-basics]].

## 2. Core concepts (in teaching order)

1. [[concepts/network-devices]] - NIC, switch, router, access point, modem.
2. [[concepts/wifi-vs-ethernet]] - two ways to connect.
3. [[concepts/ip-addressing]] - IPv4, IPv6, private vs public.
4. [[concepts/subnet-mask-and-default-gateway]] - local vs remote, the way out.
5. [[concepts/mac-addresses-and-arp]] - the hardware address under the IP address.
6. [[concepts/dhcp]] - automatic setup.
7. [[concepts/nat]] - many devices share one public address.
8. [[concepts/dns]] - names to addresses.
9. [[concepts/ports-tcp-udp]] - which program, and how reliably.
10. [[concepts/layered-models]] - OSI and TCP/IP, kept simple.
11. [[concepts/web-request-journey]] - everything together in one example.
12. [[concepts/proxy-and-vpn]] and [[concepts/captive-portal]] - things in the middle.

- One-sentence story of a web request: DNS finds the server's address, then the browser sends an HTTP request over TCP/IP, and the server sends the page back in packets ([[sources/mdn-how-the-web-works]]).

## 3. How to troubleshoot

- Work layer by layer from the bottom: physical, link, addresses, gateway, Internet, names, application ([[sources/ciscopress-troubleshooting-methods]], [[sources/wikipedia-osi-model]]).
- ping is the primary tool for connectivity, reachability and name resolution ([[sources/ms-ping]]).
- Details: [[troubleshooting/bottom-up-method]] and [[troubleshooting/tools]].

## 4. Common issues and remedies

- Nine issues with symptom, cause, check and remedy: [[troubleshooting/common-issues]].

## Suggested deck outline (about 20 slides)

| Part | Slides | Wiki pages |
|---|---|---|
| Title + agenda | 2 | this page |
| What is a network | 3 | [[concepts/network-basics]], [[concepts/network-devices]], [[concepts/wifi-vs-ethernet]] |
| Core concepts | 7 | IP addressing, subnet/gateway, DHCP, NAT, DNS, ports/TCP/UDP, layers |
| A web request, step by step | 1-2 | [[concepts/web-request-journey]] |
| Troubleshooting method + tools | 3 | [[troubleshooting/bottom-up-method]], [[troubleshooting/tools]] |
| Common issues and remedies | 3-4 | [[troubleshooting/common-issues]] |
| Recap | 1 | this page |

Browse every page in [[index]].
