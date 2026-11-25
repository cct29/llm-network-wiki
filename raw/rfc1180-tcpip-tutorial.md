---
url: https://www.rfc-editor.org/rfc/rfc1180.html
title: RFC 1180 - A TCP/IP Tutorial
publisher: RFC Editor (IETF)
fetched: 2026-11-25
fetch_status: ok
---
# RFC 1180 A TCP/IP Tutorial - extract

Faithful extract in own words. Short quotes are in quotation marks.

- A node stacks: applications, then TCP or UDP, then IP, then ARP and the Ethernet driver. "It is this logical structure that determines the behavior of the computer on the internet."
- Data goes down the stack when sent and up when received. Each layer adds or removes its own header.
- IP hides the physical network from applications. A new network type needs only a new driver below IP.
- An Ethernet address is 6 bytes and set by the manufacturer. It is unique for each interface on an Ethernet. The broadcast address FF-FF-FF-FF-FF-FF reaches every device on the segment.
- ARP translates IP addresses to Ethernet addresses. The ARP table fills on demand. A request is broadcast; the owner of the IP address replies directly. If no reply comes, the IP packet is dropped, and the sender cannot tell this apart from a broken network.
- An IP address is 4 bytes, with a network part and a host part. It must be unique in an internet.
- Direct routing: the destination is on the same IP network, so the packet goes straight to its Ethernet address.
- Indirect routing: the destination is on another network, so the packet goes to a router that forwards it to the next network.
- The route table is keyed by network number. A packet is never forwarded back out of the interface it came in on.
- The tutorial lists "default gateway" only as a further-reading topic. It does not explain it.
- UDP: connectionless, "does not guarantee delivery", keeps message boundaries, optional checksum.
- TCP: connection-oriented, full-duplex byte stream, retransmits lost data. "TCP guarantees delivery, whereas UDP does not."
- Ports let several applications share one IP stack. Ports are numbered from zero. Servers listen on well-known ports (example: TELNET on port 23). UDP and TCP have separate port spaces.
