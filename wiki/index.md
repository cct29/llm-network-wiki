---
title: Index
type: index
sources: []
updated: 2026-11-25
---
# Index

Catalog of every wiki page. One line per page.

## Start here

- [[overview]] - Beginner overview of networking and the suggested deck outline.
- [[log]] - Append-only log of scope decisions, ingests, lint passes and fixes.

## Concepts

- [[concepts/network-basics]] - What a network is; packets; PAN, LAN, WAN, Internet; Internet vs Web.
- [[concepts/network-devices]] - NIC, switch, router, access point, modem, firewall, hub.
- [[concepts/wifi-vs-ethernet]] - Wired vs wireless; Wi-Fi bands, range and interference.
- [[concepts/ip-addressing]] - IPv4, IPv6 in brief, private vs public, loopback and link-local addresses.
- [[concepts/subnet-mask-and-default-gateway]] - Network prefix, subnet mask, CIDR, local vs remote, default gateway.
- [[concepts/mac-addresses-and-arp]] - MAC addresses and how ARP maps IP addresses to them; conflict detection.
- [[concepts/dhcp]] - Automatic address setup: what DHCP gives, DORA, leases, APIPA fallback.
- [[concepts/nat]] - How one public address is shared by a home network; port forwarding.
- [[concepts/dns]] - Names to IP addresses: resolvers, hierarchy, caching, record types.
- [[concepts/ports-tcp-udp]] - Port numbers, common ports, TCP vs UDP, handshake.
- [[concepts/layered-models]] - OSI 7 layers and TCP/IP 4 layers, kept simple.
- [[concepts/web-request-journey]] - Step by step: what happens when you open a web page.
- [[concepts/proxy-and-vpn]] - Proxy servers and VPNs, and how they affect connectivity.
- [[concepts/captive-portal]] - Login pages on hotel and public networks, and why HTTPS fails before login.

## Troubleshooting

- [[troubleshooting/bottom-up-method]] - Layer-by-layer checklist from cable to application, plus other methods.
- [[troubleshooting/tools]] - ipconfig/ip, ping, tracert/traceroute, nslookup/dig, netstat/ss for Windows, Linux, macOS.
- [[troubleshooting/common-issues]] - Nine common problems with symptom, cause, check and remedy.

## Sources

- [[sources/cisco-networking-basics]] - Networking Basics - What You Need to Know: Vendor overview of a business network: what a network connects and the roles of switch, router and access point.
- [[sources/ciscopress-troubleshooting-methods]] - Network Maintenance and Troubleshooting Methods (structured troubleshooting approaches): Book chapter excerpt on structured troubleshooting: top-down, bottom-up, divide-and-conquer, follow-the-path, spot-the-differences, move-the-problem.
- [[sources/man7-ip]] - ip(8) - Linux manual page: Linux manual page for ip: show and change addresses (ip addr), routes (ip route), links and the neighbour (ARP) table.
- [[sources/man7-ping]] - ping(8) - Linux manual page: Linux ping reference: ICMP echo, the `-c` count option, one-second default interval, summary statistics on finish or Ctrl+C, and exit codes.
- [[sources/man7-ss]] - ss(8) - Linux manual page: Linux manual page for ss: socket statistics similar to netstat, with flags for TCP, UDP, listening, numeric and process output.
- [[sources/mdn-how-internet-works]] - How does the Internet work?: Beginner explanation of how computers join into networks: cables or Wi-Fi, switches with MAC addresses, routers with IP addresses, modems, ISPs, and domain names as aliases for IP addresses.
- [[sources/mdn-how-the-web-works]] - How the web works: Step-by-step account of what happens when you open a web page: DNS lookup, HTTP request over TCP/IP, packets, and HTTP status codes.
- [[sources/ms-ipconfig]] - ipconfig: Reference for the Windows ipconfig command: show configuration, /all, /release, /renew, /flushdns, /displaydns, and APIPA detection.
- [[sources/ms-netstat]] - netstat: Reference for the Windows netstat command: connections, listening ports, process IDs, routing table, and TCP states.
- [[sources/ms-nslookup]] - nslookup: Reference for the nslookup command: modes, querying a chosen DNS server, record types, and the meaning of its error messages.
- [[sources/ms-ping]] - ping: Reference for the Windows ping command: ICMP echo, round-trip time, defaults, and the tip that ping by IP working but by name failing points to name resolution.
- [[sources/ms-support-fix-wifi]] - Fix Wi-Fi connection issues in Windows: Microsoft's end-user checklist for Wi-Fi and 'no Internet' problems: basic checks, router restart, command resets, driver, ping the gateway, proxy, 169.254 addresses, DNS checks.
- [[sources/ms-tcpip-connectivity]] - TCP/IP connectivity issues troubleshooting: IT-pro article on TCP connectivity failures: handshake, retransmissions, resets, checking a listening port, firewall drops, UDP port unreachable.
- [[sources/ms-tracert]] - tracert: Reference for the Windows tracert command: TTL-based path discovery, asterisks for silent hops, output columns, and pathping.
- [[sources/rfc1180-tcpip-tutorial]] - RFC 1180 - A TCP/IP Tutorial: Classic IETF tutorial on the TCP/IP stack: layers, Ethernet addresses, ARP, direct and indirect IP routing, UDP vs TCP, and port numbers.
- [[sources/wikipedia-arp]] - Address Resolution Protocol: Explains ARP: mapping IPv4 addresses to MAC addresses, the ARP cache, ARP probes for address conflict detection (RFC 5227), and NDP in IPv6.
- [[sources/wikipedia-captive-portal]] - Captive portal: Explains captive portals: the login or terms page on hotel and public networks, how redirection works, how devices detect it, and HTTPS problems.
- [[sources/wikipedia-computer-network]] - Computer network: Broad article on computer networks: hosts, packets, media, devices (NIC, hub, switch, router, modem, firewall), network scales (PAN, LAN, WAN, internet) and performance terms (bandwidth, latency, packet loss, congestion).
- [[sources/wikipedia-dhcp]] - Dynamic Host Configuration Protocol: Explains DHCP: what settings it hands out, the four DORA steps, leases and renewal, and UDP ports 67/68.
- [[sources/wikipedia-dig]] - dig (command): Explains the dig DNS query tool: platforms, querying a chosen server and record type, and relation to nslookup.
- [[sources/wikipedia-dns]] - Domain Name System: Explains DNS: names to IP addresses, the hierarchy (root, TLD, authoritative), recursive resolvers, caching with TTL, record types, and port 53.
- [[sources/wikipedia-ifconfig]] - ifconfig: Explains ifconfig: Unix interface tool, still used on BSD and macOS for viewing, deprecated on Linux in favor of ip.
- [[sources/wikipedia-internet-protocol-suite]] - Internet protocol suite: Describes the four-layer TCP/IP model (link, internet, transport, application), example protocols per layer, and how it maps to OSI.
- [[sources/wikipedia-ip-address]] - IP address: Defines an IP address conflict and its effects (one or both devices lose connectivity; a conflict with the gateway can affect the whole LAN; operating systems warn about it), and explains static vs dynamic (DHCP) address assignment.
- [[sources/wikipedia-ipv6]] - IPv6: Brief facts on IPv6: why it exists, 128-bit addresses, notation and the :: shortcut, dual-stack, and SLAAC self-configuration.
- [[sources/wikipedia-link-local-address]] - Link-local address: Explains link-local addresses: IPv4 169.254.0.0/16 (APIPA) used when DHCP fails, IPv6 fe80::/10, and that routers do not forward them.
- [[sources/wikipedia-nat]] - Network address translation: Explains network address translation, port address translation, why NAT exists (IPv4 exhaustion), the inbound-connection limit, and port forwarding.
- [[sources/wikipedia-osi-model]] - OSI model: Describes the seven-layer OSI reference model with roles, examples and data units, and compares it with TCP/IP.
- [[sources/wikipedia-ping]] - Ping (networking utility): Explains ping in general: ICMP echo request and reply, round-trip time, packet loss summary and TTL.
- [[sources/wikipedia-port]] - Port (computer networking): Defines ports: 16-bit numbers, well-known range, sockets, common service ports (80, 443, 22, 53, 25), and firewall filtering by port.
- [[sources/wikipedia-private-network]] - Private network: Lists the RFC 1918 private IPv4 ranges, explains that they are not routed on the Internet and are shared through NAT, and names loopback and IPv6 unique local ranges.
- [[sources/wikipedia-proxy-server]] - Proxy server: Explains proxy servers: intermediary role, forward and transparent proxies, OS and browser proxy settings, uses, and how misconfiguration causes access problems.
- [[sources/wikipedia-subnet]] - Subnet: Explains subnets, network prefix vs host part, subnet masks, CIDR notation, how a host decides local vs remote, and the default router.
- [[sources/wikipedia-traceroute]] - Traceroute: Explains traceroute vs tracert, the TTL method, default probe types per OS, asterisks, and related tools (pathping, mtr, tracepath).
- [[sources/wikipedia-vpn]] - Virtual private network: Explains VPNs: tunneling and encryption over a public network, split tunneling, DNS leaks, and consumer VPN use.
- [[sources/wikipedia-wifi]] - Wi-Fi: Explains Wi-Fi: IEEE 802.11, frequency bands and their range/speed trade-off, access points, range, channels, interference, and comparison with Ethernet.
