---
url: https://man7.org/linux/man-pages/man8/ss.8.html
title: ss(8) - Linux manual page
publisher: man7.org (Linux man-pages project)
fetched: 2026-11-25
fetch_status: ok
---
# ss(8) Linux manual page - extract

Faithful extract in own words. Short quotes are in quotation marks.

- "ss is used to dump socket statistics." It shows information "similar to netstat".
- `-t`: TCP sockets. `-u`: UDP sockets.
- `-l`: only listening sockets (hidden by default).
- `-n`: do not resolve service names.
- `-p`: show the processes that use the sockets.
- `-a`: listening and non-listening sockets (for TCP: established connections too).
- Example: `ss -t -a` displays all TCP sockets.
