---
title: DHCP (automatic address setup)
type: concept
sources: [wikipedia-dhcp, wikipedia-link-local-address, wikipedia-ipv6, ms-ipconfig]
updated: 2026-11-25
---
# DHCP

## Plain definition

- DHCP (Dynamic Host Configuration Protocol) gives devices their network settings automatically, so no one must type them in by hand ([[sources/wikipedia-dhcp]]).

## What DHCP hands out

- IP address, subnet mask, default gateway (router), DNS servers, and other settings ([[sources/wikipedia-dhcp]]).

## The four steps: DORA

1. **Discover** - the new device broadcasts "is there a DHCP server?" ([[sources/wikipedia-dhcp]])
2. **Offer** - a server reserves an address and offers it ([[sources/wikipedia-dhcp]])
3. **Request** - the device accepts one offer ([[sources/wikipedia-dhcp]])
4. **Acknowledge** - the server confirms, with the lease time; the device configures itself ([[sources/wikipedia-dhcp]])

## Leases

- An address is lent for a limited time, the lease. The device tries to renew it after half the lease time ([[sources/wikipedia-dhcp]]).
- If renewal fails and the lease expires, the device must stop using the address and start again ([[sources/wikipedia-dhcp]]).

## Ports

- DHCP uses UDP: the server listens on port 67, the client on port 68 ([[sources/wikipedia-dhcp]]).

## When DHCP fails

- If no DHCP server answers, an IPv4 device can give itself a link-local address from 169.254.0.0/16. Windows calls this APIPA ([[sources/wikipedia-link-local-address]], [[sources/ms-ipconfig]]).
- That address works only on the local link, because routers do not forward link-local packets ([[sources/wikipedia-link-local-address]]). See [[troubleshooting/common-issues]].
- IPv6 devices can also configure themselves without DHCP (SLAAC) ([[sources/wikipedia-ipv6]]).

## Useful commands

- Windows: `ipconfig /release` gives the address back; `ipconfig /renew` asks for a new lease ([[sources/ms-ipconfig]]). See [[troubleshooting/tools]].

## Related

- [[concepts/ip-addressing]]
- [[concepts/subnet-mask-and-default-gateway]]
