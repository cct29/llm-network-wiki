---
url: https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/tcp-ip-connectivity-issues-troubleshooting
title: TCP/IP connectivity issues troubleshooting
publisher: Microsoft Learn
fetched: 2026-11-25
fetch_status: ok. Replaces https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/tcpip-troubleshooting-guidance, which returned HTTP 404.
---
# TCP/IP connectivity issues troubleshooting (Microsoft Learn) - extract

Faithful extract in own words. Short quotes are in quotation marks. The article targets IT professionals.

- TCP is connection-oriented and reliable. A session starts with a three-way handshake, then data transfer, then a four-way close.
- A TCP reset (RST) ends a session abruptly.
- If no response comes, TCP retransmits. A lost SYN is retransmitted 3 times by default; lost data 5 times.
- If SYN packets reach the server but get no answer, check that the port is in LISTENING state with `netstat -anob`.
- If the port listens and there is still no answer, the local firewall (Windows Filtering Platform) may drop the packet.
- UDP is connectionless; no retransmissions or resets. A UDP packet to a closed port gets an ICMP "Port Unreachable" message.
- Devices in the middle (for example WAN accelerators) can modify packets and cause resets.
