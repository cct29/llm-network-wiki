---
url: https://en.wikipedia.org/wiki/Dig_(command)
title: dig (command)
publisher: Wikipedia
fetched: 2026-11-25
fetch_status: ok
---
# dig (Wikipedia) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- dig is a "network administration command-line tool for querying the Domain Name System (DNS)". Part of the BIND suite.
- Available on Linux, the BSDs, macOS, Windows, Solaris and others.
- `dig wikimedia.org MX @ns0.wikimedia.org` asks a specific name server for MX records. Without `@server`, dig uses the system's default resolver (usually from resolv.conf).
- Ask for a single record type such as A, CNAME or MX; ANY queries are deprecated.
- Output can be shortened with `+noall +answer`.
- dig "supersedes in functionality older tools, such as nslookup", but both are still used.
