---
url: https://en.wikipedia.org/wiki/Internet_protocol_suite
title: Internet protocol suite
publisher: Wikipedia
fetched: 2026-11-25
fetch_status: ok (long page; first 100000 characters read)
---
# Internet protocol suite (Wikipedia) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- Commonly called TCP/IP: "a framework for organizing the communication protocols used in the internet and similar computer networks". Core protocols: TCP, UDP, IP.
- Four layers, lowest to highest:
  - Link: communication inside one network segment (examples: ARP, PPP).
  - Internet: "internetworking between independent networks"; routes packets (IPv4, IPv6, ICMP).
  - Transport: host-to-host. TCP is connection-oriented and reliable; UDP is connectionless and best-effort. Others: QUIC, SCTP.
  - Application: data exchange for user applications (HTTP, FTP, SMTP, DHCP).
- TCP/IP predates the OSI model. The TCP/IP application layer is often compared to OSI layers 5-7 together. The link layer matches functions in OSI layer 2. Transport roughly matches OSI layer 4.
- Encapsulation: data moving down the stack is wrapped again at each level.
