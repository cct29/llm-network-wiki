---
url: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat
title: netstat
publisher: Microsoft Learn
fetched: 2026-11-25
fetch_status: ok
---
# netstat (Microsoft Learn) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- netstat shows active TCP connections, listening ports, Ethernet statistics, the IP routing table and protocol statistics. Without parameters it shows active TCP connections.
- `-a`: all active TCP connections and the TCP and UDP ports the computer listens on.
- `-n`: show addresses and ports as numbers; no name lookup.
- `-o`: show the process ID (PID) for each connection; find the program in Task Manager.
- `-b`: show the program that made each connection (needs permissions).
- `-r`: show the IP routing table (same as `route print`).
- Columns: Proto, Local address, Foreign address, State.
- States include LISTEN, ESTABLISHED, TIME_WAIT (shown as TIMED_WAIT), CLOSE_WAIT, SYN_SEND and others.
