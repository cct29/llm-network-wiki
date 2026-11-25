---
title: IP addressing (IPv4, IPv6, private vs public)
type: concept
sources: [mdn-how-internet-works, mdn-how-the-web-works, rfc1180-tcpip-tutorial, wikipedia-subnet, wikipedia-private-network, wikipedia-ipv6, wikipedia-link-local-address, wikipedia-nat, wikipedia-ip-address]
updated: 2026-11-25
---
# IP addressing

## What an IP address is

- An IP address identifies a device on an IP network, like a street address. A device gets one when it connects to a network ([[sources/mdn-how-internet-works]]).
- Routers use IP addresses to move packets between networks ([[sources/mdn-how-internet-works]]).
- An IP address must be unique within an internet ([[sources/rfc1180-tcpip-tutorial]]). Two devices with the same address cause an IP address conflict ([[sources/wikipedia-ip-address]]).

## Static vs dynamic addresses

- **Static:** set by hand on the device. Routers and servers usually have static addresses ([[sources/wikipedia-ip-address]]).
- **Dynamic:** assigned automatically by DHCP from a pool, for a limited time. This is the default on modern desktop systems ([[sources/wikipedia-ip-address]]). See [[concepts/dhcp]].

## IPv4

- An IPv4 address is 4 bytes (32 bits), written as four numbers with dots, for example `192.0.2.172` ([[sources/rfc1180-tcpip-tutorial]], [[sources/wikipedia-ipv6]], [[sources/mdn-how-the-web-works]]).
- It has two parts: a network part (prefix) and a host part ([[sources/rfc1180-tcpip-tutorial]], [[sources/wikipedia-subnet]]). The subnet mask tells which part is which. See [[concepts/subnet-mask-and-default-gateway]].
- IPv4 has about 4.3 billion addresses, which is not enough for every device ([[sources/wikipedia-nat]]).

## IPv6 (in brief)

- IPv6 was created because IPv4 addresses were running out ([[sources/wikipedia-ipv6]]).
- An IPv6 address is 128 bits, written as eight groups of four hex digits separated by colons. One run of zero groups can be shortened to `::`. Example: `2001:db8::8a2e:370:7334` ([[sources/wikipedia-ipv6]]).
- Many devices run IPv4 and IPv6 at the same time ("dual-stack") ([[sources/wikipedia-ipv6]]).
- IPv6 devices can configure their own address without DHCP (SLAAC) ([[sources/wikipedia-ipv6]]).

## Private vs public addresses

| Range (RFC 1918) | Example | Source |
|---|---|---|
| 10.0.0.0 - 10.255.255.255 (10.0.0.0/8) | 10.0.0.5 | [[sources/wikipedia-private-network]] |
| 172.16.0.0 - 172.31.255.255 (172.16.0.0/12) | 172.16.4.20 | [[sources/wikipedia-private-network]] |
| 192.168.0.0 - 192.168.255.255 (192.168.0.0/16) | 192.168.1.10 | [[sources/wikipedia-private-network]] |

- Private addresses are for use inside homes and organizations. Packets to or from them "cannot be routed through the public Internet" ([[sources/wikipedia-private-network]]).
- A public address is reachable on the Internet. Most ISPs give a home only one public IPv4 address; [[concepts/nat]] lets all home devices share it ([[sources/wikipedia-private-network]]).

## Special addresses

| Address | Meaning | Source |
|---|---|---|
| 127.0.0.0/8 (for example 127.0.0.1) and `::1` | Loopback: the device itself | [[sources/wikipedia-private-network]] |
| 169.254.0.0/16 | IPv4 link-local, self-assigned when DHCP fails (Windows calls it APIPA) | [[sources/wikipedia-link-local-address]] |
| fe80::/10 | IPv6 link-local | [[sources/wikipedia-link-local-address]] |
| fc00::/7 | IPv6 unique local (private) | [[sources/wikipedia-private-network]] |

- Routers do not forward link-local packets, so a 169.254.x.x address cannot reach the Internet ([[sources/wikipedia-link-local-address]]). See [[troubleshooting/common-issues]].

## Related

- [[concepts/dhcp]] - how a device gets its address automatically.
- [[concepts/mac-addresses-and-arp]] - the hardware address beneath the IP address.
