---
url: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping
title: ping
publisher: Microsoft Learn
fetched: 2026-11-25
fetch_status: ok
---
# ping (Microsoft Learn) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- ping verifies IP-level connectivity by sending ICMP echo Request messages and showing the echo Replies with round-trip times.
- "ping is the primary TCP/IP command used to troubleshoot connectivity, reachability, and name resolution."
- If pinging the IP address works but pinging the computer name does not, you might have a name resolution problem (Hosts file, DNS, or NetBIOS).
- `/t`: ping until stopped (CTRL+C to quit).
- `/n <count>`: number of echo requests; default 4.
- `/w <timeout>`: wait time in ms; default 4000. No reply in time shows "Request timed out".
- `/4` and `/6`: force IPv4 or IPv6 when the target is a name.
- `/a`: resolve the address to a host name.
- Example output line: "Reply from 192.168.239.132: bytes=32 time=101ms TTL=124".
