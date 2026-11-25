---
title: Subnet mask and default gateway
type: concept
sources: [wikipedia-subnet, rfc1180-tcpip-tutorial, wikipedia-dhcp, ms-ipconfig]
updated: 2026-11-25
---
# Subnet mask and default gateway

## Subnet

- A subnet is "a logical subdivision of an IP network". All hosts on one subnet share the same network prefix ([[sources/wikipedia-subnet]]).

## Subnet mask

- The subnet mask marks which bits of the address are the network prefix. The rest is the host part ([[sources/wikipedia-subnet]]).
- Example: address `192.0.2.130` with mask `255.255.255.0` gives network `192.0.2.0` and host `130` ([[sources/wikipedia-subnet]]).
- CIDR notation writes the prefix length after a slash. `/24` equals mask `255.255.255.0` ([[sources/wikipedia-subnet]]).
- A `/24` subnet has 254 usable host addresses, because the network and broadcast addresses are reserved ([[sources/wikipedia-subnet]]).

## Default gateway

- Each subnet has a default router (the "default gateway") for traffic that leaves the subnet ([[sources/wikipedia-subnet]]).
- A host compares the destination with its own prefix ([[sources/wikipedia-subnet]]):
  - Same network: the packet goes directly to the destination (direct routing) ([[sources/rfc1180-tcpip-tutorial]]).
  - Different network: the packet goes to a router, which forwards it (indirect routing) ([[sources/rfc1180-tcpip-tutorial]]).
- In a home, the default gateway is the home router, so every Internet-bound packet goes through it (synthesis: [[sources/wikipedia-subnet]], [[sources/rfc1180-tcpip-tutorial]]).

## Where the values come from

- DHCP usually supplies the IP address, subnet mask, default gateway and DNS servers ([[sources/wikipedia-dhcp]]). See [[concepts/dhcp]].
- On Windows, `ipconfig` shows the IPv4 and IPv6 address, subnet mask and default gateway for every adapter ([[sources/ms-ipconfig]]). See [[troubleshooting/tools]].

## Why it matters for troubleshooting

- If the device cannot reach its default gateway, it cannot reach anything outside its own subnet, including the Internet (synthesis: [[sources/wikipedia-subnet]], [[sources/rfc1180-tcpip-tutorial]]). See [[troubleshooting/common-issues]].

## Related

- [[concepts/ip-addressing]]
- [[concepts/nat]]
