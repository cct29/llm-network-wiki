---
url: https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol
title: Dynamic Host Configuration Protocol
publisher: Wikipedia
fetched: 2026-11-25
fetch_status: ok (long page; first 100000 characters read)
---
# DHCP (Wikipedia) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- DHCP is a client-server network management protocol. It automatically gives devices an IP address and other network settings, so no one has to configure each device by hand.
- It hands out: IP address, subnet mask, default gateway (router option), DNS servers, and other settings such as domain name and time servers.
- Four steps (DORA):
  1. Discover - the client broadcasts DHCPDISCOVER to find a server.
  2. Offer - a server reserves an address and replies with DHCPOFFER.
  3. Request - the client accepts one offer with DHCPREQUEST.
  4. Acknowledge - the server sends DHCPACK with the lease time and settings; the client configures its interface.
- "DHCP clients are allocated leases that last for some period of time." Clients try to renew after half the lease. If renewal and rebinding fail, the lease expires; the client must stop using the address and start again with DISCOVER.
- "The server listens on UDP port number 67, and the client listens on UDP port number 68."
