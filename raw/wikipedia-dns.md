---
url: https://en.wikipedia.org/wiki/Domain_Name_System
title: Domain Name System
publisher: Wikipedia
fetched: 2026-11-25
fetch_status: ok (long page; first 100000 characters read). Replaces the Cloudflare page "What is DNS?", which returned HTTP 403.
---
# Domain Name System (Wikipedia) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- DNS "translates readily memorized domain names to the numerical IP addresses" that devices need. It is often called a phone book for the Internet.
- Names are read right to left. "The rightmost label conveys the top-level domain (TLD)."
- "The top of the hierarchy is served by the root name servers."
- Authoritative servers give answers from data configured by the original source (the domain owner).
- A resolver is the client side. In a recursive query, the DNS server answers fully by asking other name servers as needed. Home routers and ISPs often run recursive resolvers.
- "Each DNS query result comes with a time to live (TTL)." Cached answers stay valid until the TTL expires, so DNS changes do not spread instantly.
- Record types: A maps a name to an IPv4 address; AAAA is the IPv6 equivalent; MX names the mail server; CNAME is an alias.
- DNS uses port 53. Most queries use UDP. Large responses and zone transfers use TCP.
