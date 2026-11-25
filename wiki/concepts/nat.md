---
title: NAT (network address translation)
type: concept
sources: [wikipedia-nat, wikipedia-private-network]
updated: 2026-11-25
---
# NAT (network address translation)

## Plain definition

- NAT is "a method of mapping an IP address space into another". A router rewrites the address information in packets as they pass through ([[sources/wikipedia-nat]]).

## Why it exists

- IPv4 has only about 4.3 billion addresses. NAT helps conserve them ([[sources/wikipedia-nat]]).
- Most ISPs give a home one public IPv4 address. A NAT gateway lets many devices with private addresses share it ([[sources/wikipedia-private-network]], [[sources/wikipedia-nat]]).

## How it works (port address translation)

- The common home form is port address translation (PAT), also called IP masquerading or NAT overload. It also rewrites port numbers ([[sources/wikipedia-nat]]).
- The router tracks each outgoing connection by port. When a reply comes back, it knows which inside device to send it to ([[sources/wikipedia-nat]]).

## Consequences

- Connections started from inside work normally ([[sources/wikipedia-nat]]).
- Outside hosts generally cannot start a connection to an inside device ([[sources/wikipedia-nat]]).
- Port forwarding opens a chosen port and sends that traffic to a chosen inside device ([[sources/wikipedia-nat]]).

## Related

- [[concepts/ip-addressing]] - private vs public addresses.
- [[concepts/ports-tcp-udp]]
- [[concepts/web-request-journey]]
