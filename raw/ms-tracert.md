---
url: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracert
title: tracert
publisher: Microsoft Learn
fetched: 2026-11-25
fetch_status: ok
---
# tracert (Microsoft Learn) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- tracert finds the path to a destination. It sends ICMP echo Requests with TTL values that grow by 1 each time.
- Each router lowers the TTL by at least 1. When TTL reaches 0, the router returns an ICMP time Exceeded message. That reply reveals the router.
- Default maximum is 30 hops (`/h` changes it).
- Some routers do not send time Exceeded messages. Then a row of asterisks (`*`) appears for that hop.
- Columns: hop number; three round-trip times in ms; router IP address or name.
- Latency can rise with congestion, poor link quality and distance between hops.
- `/d`: do not resolve router names (faster).
- For latency and packet loss per router, use `pathping`.
