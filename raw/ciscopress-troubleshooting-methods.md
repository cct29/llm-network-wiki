---
url: https://www.ciscopress.com/articles/article.asp?p=2273070&seqNum=2
title: Network Maintenance and Troubleshooting Methods (structured troubleshooting approaches)
publisher: Cisco Press
fetched: 2026-11-25
fetch_status: ok
---
# Structured troubleshooting approaches (Cisco Press) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- All structured methods rely on "systematic elimination of hypothetical causes" to narrow and isolate the problem.
- Top-down: start at the application layer and go down the OSI model. Good when users report application problems.
- Bottom-up: start at the physical layer and work up. Good where hardware problems are common. Can be slow in large networks.
- Divide-and-conquer: start in the middle (network layer) with ping and trace. If ping works, look higher; if it fails, look lower. "Ping is an excellent connectivity testing tool."
- Follow-the-path: find the real traffic path and check only links and devices on that path.
- Spot-the-differences: compare a working and a non-working setup. It can fix the problem without showing the root cause.
- Move-the-problem: swap cables, ports or devices and see if the problem moves. It assumes one faulty component.
- Write down findings, so another person can continue.
