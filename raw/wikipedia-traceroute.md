---
url: https://en.wikipedia.org/wiki/Traceroute
title: Traceroute
publisher: Wikipedia
fetched: 2026-11-25
fetch_status: ok
---
# Traceroute (Wikipedia) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- Traceroute shows the route and the delay at each hop across an IP network. Ping reports only the final round-trip time.
- Unix-like systems (Linux, macOS, FreeBSD) use `traceroute`. Windows uses `tracert`.
- It sends packets with TTL "starting with TTL value of one" and increasing. Each router decrements TTL; at zero it drops the packet and returns ICMP Time Exceeded.
- Unix traceroute sends UDP probes by default (`-I` for ICMP). "On Windows, tracert sends ICMP Echo Request packets".
- Related tools: PathPing (Windows, combines ping and tracert), MTR (Unix-like and Windows), tracepath (Linux, no superuser needed).
- An asterisk means no reply within the timeout for that probe. Routers may not reply or may rate-limit ICMP, and firewalls can block the probes.
