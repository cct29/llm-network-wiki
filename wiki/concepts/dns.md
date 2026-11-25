---
title: DNS (Domain Name System)
type: concept
sources: [wikipedia-dns, mdn-how-the-web-works, mdn-how-internet-works, ms-ipconfig, ms-nslookup, ms-ping]
updated: 2026-11-25
---
# DNS (Domain Name System)

## Plain definition

- DNS translates names people remember, such as `developer.mozilla.org`, into the IP addresses computers need ([[sources/wikipedia-dns]]).
- Analogy: DNS is the "phone book" of the Internet ([[sources/wikipedia-dns]]), or "an address book for websites" ([[sources/mdn-how-the-web-works]]).
- A domain name is only an alias. The IP address behind it can change ([[sources/mdn-how-internet-works]]). Big sites have many servers, so the address can differ by location ([[sources/mdn-how-the-web-works]]).

## Who is involved

- **Resolver (recursive resolver):** answers the question fully by asking other name servers. Home routers and ISPs often run one ([[sources/wikipedia-dns]]).
- **Root name servers:** the top of the hierarchy ([[sources/wikipedia-dns]]).
- **TLD servers:** for the rightmost label, such as `.org` ([[sources/wikipedia-dns]]).
- **Authoritative servers:** hold the official records for a domain ([[sources/wikipedia-dns]]).

## A lookup in simple steps

1. Your device asks its configured DNS resolver for the name (synthesis: [[sources/wikipedia-dns]], [[sources/mdn-how-the-web-works]]).
2. If the resolver does not have the answer cached, it asks other name servers as needed, down the hierarchy from the root through the TLD to the authoritative server (synthesis: [[sources/wikipedia-dns]]).
3. The resolver returns the IP address. Your device then connects to that address ([[sources/mdn-how-the-web-works]]).

## Caching and TTL

- Every answer has a time to live (TTL). Caches keep the answer until the TTL expires, so DNS changes do not appear everywhere at once ([[sources/wikipedia-dns]]).
- Windows keeps a local DNS cache. `ipconfig /displaydns` shows it and `ipconfig /flushdns` clears it, which also discards cached failures ([[sources/ms-ipconfig]]).

## Record types

| Record | Meaning | Source |
|---|---|---|
| A | Name to IPv4 address | [[sources/wikipedia-dns]] |
| AAAA | Name to IPv6 address | [[sources/wikipedia-dns]] |
| CNAME | Alias to another name | [[sources/wikipedia-dns]] |
| MX | Mail server for the domain | [[sources/wikipedia-dns]] |

## Transport

- DNS uses port 53, mostly over UDP; large answers use TCP ([[sources/wikipedia-dns]]).

## Testing DNS

- `nslookup <name>` asks the default DNS server; `nslookup <name> <server>` asks a chosen server ([[sources/ms-nslookup]]). See [[troubleshooting/tools]].
- Typical failure pattern: ping by IP works, ping by name fails. This points to a name resolution problem ([[sources/ms-ping]]). See [[troubleshooting/common-issues]].

## Related

- [[concepts/web-request-journey]]
- [[concepts/dhcp]] - DHCP tells the device which DNS server to use.
