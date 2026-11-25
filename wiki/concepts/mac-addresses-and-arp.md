---
title: MAC addresses and ARP
type: concept
sources: [wikipedia-computer-network, rfc1180-tcpip-tutorial, mdn-how-internet-works, wikipedia-arp, man7-ip]
updated: 2026-11-25
---
# MAC addresses and ARP

## MAC address

- Each network card (NIC) has a hardware address, the MAC address. An Ethernet MAC address is 6 bytes ([[sources/wikipedia-computer-network]], [[sources/rfc1180-tcpip-tutorial]]).
- The manufacturer usually sets it, but software can change it ([[sources/mdn-how-internet-works]]).
- Switches use MAC addresses to deliver frames inside a local network ([[sources/mdn-how-internet-works]]).
- The broadcast address FF-FF-FF-FF-FF-FF reaches every device on the local segment ([[sources/rfc1180-tcpip-tutorial]]).

## IP address vs MAC address

- The IP address says where the device is in the network of networks. The MAC address delivers the frame on the local link. Routers still need MAC addresses to hand a packet to the next device ([[sources/mdn-how-internet-works]]).

## ARP (Address Resolution Protocol)

- ARP finds the MAC address that belongs to an IPv4 address ([[sources/wikipedia-arp]], [[sources/rfc1180-tcpip-tutorial]]).
- The host broadcasts "who has this IP?"; the owner replies with its MAC address ([[sources/wikipedia-arp]]).
- Answers are stored in the ARP cache ([[sources/wikipedia-arp]]). On Linux, `ip neigh` shows this table ([[sources/man7-ip]]).
- If nobody answers, the packet is dropped. The sender cannot tell this apart from a broken network ([[sources/rfc1180-tcpip-tutorial]]).
- Before using a new IPv4 address, a host should send ARP probes to check that no one else uses it (RFC 5227, "IPv4 Address Conflict Detection") ([[sources/wikipedia-arp]]). See "IP address conflict" in [[troubleshooting/common-issues]].
- IPv6 does not use ARP. The Neighbor Discovery Protocol does the same job ([[sources/wikipedia-arp]]).

## Related

- [[concepts/network-devices]]
- [[concepts/ip-addressing]]
