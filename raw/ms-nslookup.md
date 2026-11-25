---
url: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup
title: nslookup
publisher: Microsoft Learn
fetched: 2026-11-25
fetch_status: ok
---
# nslookup (Microsoft Learn) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- nslookup shows information to diagnose DNS.
- Two modes. Noninteractive: `nslookup <name> [<dns-server>]`; without a server it uses the default DNS server. Interactive: type `nslookup` alone, then names at the `>` prompt; `exit` to leave.
- Example: `nslookup mydomain.com 1.1.1.1` asks the DNS server at 1.1.1.1.
- `-type=AAAA` asks only for IPv6 records.
- Error messages:
  - "timed out": the server did not respond in time after retries.
  - "No response from server": no DNS name server is running on that server.
  - "No records": the name is valid but has no records of that type.
  - "Nonexistent domain": the computer or domain name does not exist.
  - "Server failure": the DNS server found an internal inconsistency.
  - "Refused": the DNS server refused the request.
