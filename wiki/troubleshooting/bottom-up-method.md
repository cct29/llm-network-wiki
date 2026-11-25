---
title: Bottom-up troubleshooting method
type: troubleshooting
sources: [ciscopress-troubleshooting-methods, wikipedia-osi-model, ms-support-fix-wifi, ms-ping, ms-ipconfig, ms-nslookup, ms-tracert, wikipedia-link-local-address, wikipedia-private-network]
updated: 2026-11-25
---
# Bottom-up troubleshooting method

## The idea

- Structured troubleshooting works by "systematic elimination of hypothetical causes" ([[sources/ciscopress-troubleshooting-methods]]).
- Bottom-up means: start at the physical layer and work up to the application ([[sources/ciscopress-troubleshooting-methods]]), following the layers of the OSI model ([[sources/wikipedia-osi-model]]). See [[concepts/layered-models]].
- It suits beginners and hardware problems. It can be slow in large networks ([[sources/ciscopress-troubleshooting-methods]]).

## The ladder (check each rung before you climb)

| # | Layer | Question | How to check | Source |
|---|---|---|---|---|
| 1 | Physical | Is the device connected at all? | Wi-Fi on, airplane mode off, cable plugged in; restart modem and router (off, wait 30 s, on) | [[sources/ms-support-fix-wifi]] |
| 2 | Link | Am I on the right network? | Forget the Wi-Fi network and reconnect; try the other band; try an Ethernet cable | [[sources/ms-support-fix-wifi]] |
| 3 | Network (my settings) | Do I have a valid IP address, mask, gateway, DNS server? | `ipconfig /all` (Windows) or `ip addr` (Linux). A 169.254.x.x address means DHCP failed | [[sources/ms-ipconfig]], [[sources/wikipedia-link-local-address]] |
| 4 | Network (local) | Can I reach my default gateway? | `ping <gateway IP>` | [[sources/ms-support-fix-wifi]], [[sources/ms-ping]] |
| 5 | Network (remote) | Can I reach the Internet by IP address? | `ping` a public IP; `tracert` / `traceroute` to see where it stops | [[sources/ms-ping]], [[sources/ms-tracert]] |
| 6 | Name resolution | Do names work? | Ping by name. If IP works and name fails, it is a name resolution problem. Test with `nslookup` | [[sources/ms-ping]], [[sources/ms-nslookup]] |
| 7 | Application | Does the app or browser work? | Check proxy settings, VPN, captive portal login page | [[sources/ms-support-fix-wifi]] |

- Optional first test: ping the loopback address 127.0.0.1. It tests the device's own TCP/IP stack without the network (synthesis: [[sources/wikipedia-private-network]], [[sources/ms-ping]]).
- Stop at the first rung that fails. The problem is at that layer or below it (synthesis: [[sources/ciscopress-troubleshooting-methods]]).

## Other structured methods (good to know)

- **Top-down:** start at the application. Good when a user reports an app problem ([[sources/ciscopress-troubleshooting-methods]]).
- **Divide-and-conquer:** start in the middle with ping. If ping works, look higher; if it fails, look lower ([[sources/ciscopress-troubleshooting-methods]]).
- **Spot-the-differences:** compare with a device that works. Microsoft also advises trying the same network on another device ([[sources/ciscopress-troubleshooting-methods]], [[sources/ms-support-fix-wifi]]).
- **Move-the-problem:** swap the cable, port or device and see if the problem moves ([[sources/ciscopress-troubleshooting-methods]]).
- **Follow-the-path:** check only the devices on the real path of the traffic ([[sources/ciscopress-troubleshooting-methods]]).

## Habits

- Change one thing at a time, then test again (synthesis: [[sources/ciscopress-troubleshooting-methods]]).
- Write down what you found, so someone else can continue ([[sources/ciscopress-troubleshooting-methods]]).
- A Windows network reset is the last resort ([[sources/ms-support-fix-wifi]]).

## Related

- [[troubleshooting/tools]] - the commands.
- [[troubleshooting/common-issues]] - symptoms and remedies.
