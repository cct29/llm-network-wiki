---
url: https://en.wikipedia.org/wiki/Subnet
title: Subnet
publisher: Wikipedia
fetched: 2026-11-25
fetch_status: ok
---
# Subnet (Wikipedia) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- A subnet is "a logical subdivision of an IP network". Making subnets is called subnetting.
- An IP address has two parts: the network prefix (routing prefix) and the host identifier. Hosts on one subnet share the same prefix.
- Subnet mask (IPv4): a bitmask; a bitwise AND of the mask and an address gives the routing prefix. A /24 prefix has mask 255.255.255.0.
- CIDR notation: network address, a slash, and the prefix length. Example: 198.51.100.0/24 uses 24 bits for the network and 8 bits for hosts.
- Example: address 192.0.2.130 with mask 255.255.255.0 gives prefix 192.0.2.0 and host part 130.
- From source address, mask and destination, a host or router can decide if the destination is on a local network or a remote one. Traffic goes through a router when the prefixes differ.
- Each subnet has a default router for traffic that leaves the subnet.
- Usable hosts = 2^h - 2 (network and broadcast addresses are reserved). /24 gives 254 hosts.
