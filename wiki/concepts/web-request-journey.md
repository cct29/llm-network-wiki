---
title: The journey of a web request
type: concept
sources: [mdn-how-the-web-works, wikipedia-dhcp, wikipedia-dns, wikipedia-subnet, rfc1180-tcpip-tutorial, wikipedia-arp, wikipedia-nat, wikipedia-port, ms-tcpip-connectivity, mdn-how-internet-works, wikipedia-link-local-address, ms-ping, ms-tracert]
updated: 2026-11-25
---
# The journey of a web request

What happens when you type `https://developer.mozilla.org/` and press Enter? This page ties all core concepts together.

## Before the request: the device is set up

0. When the laptop joined the network, DHCP gave it an IP address, subnet mask, default gateway and DNS server ([[sources/wikipedia-dhcp]]). See [[concepts/dhcp]].

## The steps

1. **Find the address (DNS).** The browser asks the DNS server for the IP address of `developer.mozilla.org` ([[sources/mdn-how-the-web-works]], [[sources/wikipedia-dns]]). See [[concepts/dns]].
2. **Local or remote?** The laptop compares the server's IP with its own subnet. The server is on another network, so the packet goes to the default gateway ([[sources/wikipedia-subnet]], [[sources/rfc1180-tcpip-tutorial]]). See [[concepts/subnet-mask-and-default-gateway]].
3. **Find the gateway's MAC address (ARP).** The laptop uses ARP to learn the router's MAC address, so the frame can be delivered on the local link ([[sources/wikipedia-arp]], [[sources/rfc1180-tcpip-tutorial]]). See [[concepts/mac-addresses-and-arp]].
4. **Open a connection (TCP).** HTTPS uses port 443 ([[sources/wikipedia-port]]). TCP starts with a three-way handshake ([[sources/ms-tcpip-connectivity]]). See [[concepts/ports-tcp-udp]].
5. **Leave the home (NAT).** The home router replaces the private source address with its public address and remembers the connection by port, so the reply can come back ([[sources/wikipedia-nat]]). See [[concepts/nat]].
6. **Cross the Internet.** Routers of ISPs forward the packets network by network to the destination ([[sources/mdn-how-internet-works]]).
7. **Ask for the page (HTTP).** The browser sends an HTTP request, for example `GET`, to the server ([[sources/mdn-how-the-web-works]]).
8. **Get the answer.** The server replies "200 OK" and sends the files in packets ([[sources/mdn-how-the-web-works]]).
9. **Rebuild and show.** The browser puts the packets in order and displays the page ([[sources/mdn-how-the-web-works]]).

## Common HTTP status codes

| Code | Meaning | Source |
|---|---|---|
| 200 | Success | [[sources/mdn-how-the-web-works]] |
| 301 | Moved permanently | [[sources/mdn-how-the-web-works]] |
| 403 | Access refused | [[sources/mdn-how-the-web-works]] |
| 404 | Not found | [[sources/mdn-how-the-web-works]] |
| 503 | Server problem | [[sources/mdn-how-the-web-works]] |

## Where it can break (link to troubleshooting)

| Step | If it fails | See | Source |
|---|---|---|---|
| 0 DHCP | Device self-assigns a 169.254.x.x address | [[troubleshooting/common-issues]] | [[sources/wikipedia-link-local-address]] |
| 1 DNS | Ping by IP works, ping by name fails | [[troubleshooting/common-issues]] | [[sources/ms-ping]] |
| 2-3 Gateway | Nothing outside the local network works | [[troubleshooting/common-issues]] | [[sources/wikipedia-subnet]] |
| 4-8 Remote | Timeouts or high delay at some hop; tracert shows where | [[troubleshooting/tools]] | [[sources/ms-tracert]] |
