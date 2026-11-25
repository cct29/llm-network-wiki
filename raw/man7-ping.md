---
url: https://man7.org/linux/man-pages/man8/ping.8.html
title: ping(8) - Linux manual page
publisher: man7.org (Linux man-pages project)
fetched: 2026-11-25
fetch_status: ok (fetched during lint to fill the Linux ping gap)
---
# ping(8) Linux manual page - extract

Faithful extract in own words. Short quotes are in quotation marks.

- ping sends ICMP ECHO_REQUEST to "elicit an ICMP ECHO_RESPONSE from a host or gateway".
- `-c count`: "Stop after sending count ECHO_REQUEST packets."
- The page does not state the default in words. The summary appears when the count is reached or when the program gets SIGINT (Ctrl+C), so without `-c` ping keeps going until interrupted.
- Default interval: one second between packets.
- At the end, "Round-trip times and packet loss statistics are computed" and printed.
- Exit status: 0 if replies came back; 1 if no replies; 2 for other errors. This "makes it possible to use the exit code to see if a host is alive or not."
