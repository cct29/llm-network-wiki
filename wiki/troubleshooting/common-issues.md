---
title: Common network issues and remedies
type: troubleshooting
sources: [ms-support-fix-wifi, ms-ipconfig, ms-ping, ms-nslookup, ms-tracert, wikipedia-link-local-address, wikipedia-dhcp, wikipedia-wifi, wikipedia-arp, rfc1180-tcpip-tutorial, wikipedia-subnet, wikipedia-computer-network, wikipedia-captive-portal, wikipedia-proxy-server, wikipedia-vpn, wikipedia-dns, man7-ip, wikipedia-ip-address]
updated: 2026-11-25
---
# Common network issues and remedies

Each issue has four parts: symptom, likely cause, how to check, remedy. Facts are cited per bullet. Work through [[troubleshooting/bottom-up-method]] when you do not know where to start. Commands are in [[troubleshooting/tools]].

## 1. No connection at all

- **Symptom:** No network icon, "not connected", or no Wi-Fi networks listed ([[sources/ms-support-fix-wifi]]).
- **Likely cause:** Wi-Fi turned off, airplane mode on, a hardware Wi-Fi switch off, a driver problem, or a modem/router fault ([[sources/ms-support-fix-wifi]]).
- **How to check:** Check Wi-Fi and airplane mode. Try the same network on another device. Check that the adapter appears in Device Manager ([[sources/ms-support-fix-wifi]]).
- **Remedy:** Turn Wi-Fi on and airplane mode off. Restart modem and router: power off, wait at least 30 seconds, power on. Reinstall or update the adapter driver. Run the network troubleshooter ([[sources/ms-support-fix-wifi]]).

## 2. Weak or dropping Wi-Fi

- **Symptom:** Low signal bars, the connection drops often, or speed changes a lot ([[sources/ms-support-fix-wifi]]).
- **Likely cause:** Distance from the access point; walls and metal; interference on 2.4 GHz (microwave ovens, cordless phones, Bluetooth); crowded channels ([[sources/wikipedia-wifi]]). Adapter power saving can also cause drops ([[sources/ms-support-fix-wifi]]).
- **How to check:** Move closer to the router and compare. Try the other band (2.4 GHz vs 5 GHz). Test with an Ethernet cable ([[sources/ms-support-fix-wifi]]).
- **Remedy:** Move closer or remove obstructions. Change the router channel; in 2.4 GHz use 1, 6 or 11 ([[sources/ms-support-fix-wifi]], [[sources/wikipedia-wifi]]). Set adapter power saving to maximum performance ([[sources/ms-support-fix-wifi]]). Use Ethernet for devices that need a stable link ([[sources/wikipedia-wifi]]).

## 3. 169.254.x.x address (APIPA)

- **Symptom:** "Connected, no Internet". `ipconfig` shows an address that starts with 169.254 ([[sources/ms-support-fix-wifi]], [[sources/ms-ipconfig]]).
- **Likely cause:** The device asked for an address by DHCP and got no answer, so it gave itself a link-local address ([[sources/wikipedia-link-local-address]]). The router's DHCP may be off ([[sources/ms-support-fix-wifi]]).
- **How to check:** `ipconfig /all` (Windows) or `ip addr` (Linux). Look for an address that starts with 169.254 ([[sources/ms-ipconfig]], [[sources/man7-ip]], [[sources/wikipedia-link-local-address]]).
- **Remedy:** `ipconfig /release` then `ipconfig /renew` ([[sources/ms-ipconfig]]). Restart the router. Check that DHCP is on in the router ([[sources/ms-support-fix-wifi]]).
- **Why it fails:** Routers do not forward link-local packets, so this address cannot reach the Internet ([[sources/wikipedia-link-local-address]]).

## 4. DNS failure (ping by IP works, by name fails)

- **Symptom:** Websites do not open by name, but `ping` to an IP address works ([[sources/ms-ping]]).
- **Likely cause:** Name resolution problem: DNS server not set, not reachable, or not answering; or a bad cached entry ([[sources/ms-ping]], [[sources/ms-support-fix-wifi]], [[sources/ms-ipconfig]]).
- **How to check:** `ipconfig /all` to see the DNS server, then ping it ([[sources/ms-support-fix-wifi]]). `nslookup example.com`, then `nslookup example.com 1.1.1.1` to compare with another DNS server ([[sources/ms-nslookup]]). Read the error: "timed out" or "No response from server" points to the server; "Nonexistent domain" means the name does not exist ([[sources/ms-nslookup]]).
- **Remedy:** `ipconfig /flushdns` to clear cached failures ([[sources/ms-ipconfig]]). Renew the DHCP lease so the device gets correct DNS settings ([[sources/wikipedia-dhcp]], [[sources/ms-ipconfig]]). If one DNS server fails, use another one (synthesis: [[sources/ms-nslookup]]).
- **Note:** After a DNS change, old answers can live in caches until their TTL expires ([[sources/wikipedia-dns]]).

## 5. IP address conflict

- **Symptom:** The operating system warns about an address conflict, and one or both devices stop working on the network. If the conflict involves the default gateway, every device on the LAN can be affected ([[sources/wikipedia-ip-address]]).
- **Likely cause:** Two devices on the same network claim the same IP address ([[sources/wikipedia-ip-address]]). Each IP address must be unique ([[sources/rfc1180-tcpip-tutorial]]). When people and systems assign addresses in different ways (some static by hand, some by DHCP), "any of them may be at fault" ([[sources/wikipedia-ip-address]]).
- **How to check:** Hosts send ARP probes to detect a conflict before they use an address (RFC 5227) ([[sources/wikipedia-arp]]). Compare `ipconfig /all` on the two devices ([[sources/ms-ipconfig]]). Look at the ARP table with `ip neigh` (Linux) ([[sources/man7-ip]]).
- **Remedy:** Set ordinary devices to get an address automatically (DHCP); this is the default on modern desktop systems ([[sources/wikipedia-ip-address]], [[sources/wikipedia-dhcp]]). Then `ipconfig /release` and `ipconfig /renew` ([[sources/ms-ipconfig]]). Give a static address by hand only to infrastructure such as routers ([[sources/wikipedia-ip-address]]).

## 6. Cannot reach the default gateway

- **Symptom:** `ping <gateway IP>` gets "Request timed out". Nothing outside the local network works ([[sources/ms-support-fix-wifi]], [[sources/ms-ping]]).
- **Likely cause:** Weak or broken link (Wi-Fi or cable), wrong IP settings, or a router fault. Every packet for another network must go through the gateway ([[sources/wikipedia-subnet]], [[sources/rfc1180-tcpip-tutorial]]).
- **How to check:** `ipconfig` to find the gateway address and check that your address is in the same subnet ([[sources/ms-ipconfig]], [[sources/wikipedia-subnet]]). Ping the gateway ([[sources/ms-support-fix-wifi]]).
- **Remedy:** If the ping fails over Wi-Fi, connect directly to the modem or router with an Ethernet cable to test ([[sources/ms-support-fix-wifi]]). Restart the router. Renew the IP address ([[sources/ms-support-fix-wifi]]).

## 7. Slow network

- **Symptom:** Pages load slowly, video buffers, high ping times ([[sources/ms-support-fix-wifi]], [[sources/ms-tracert]]).
- **Likely cause:** Congestion (too much traffic causes queueing delay and packet loss) ([[sources/wikipedia-computer-network]]); weak Wi-Fi or a shared, crowded channel ([[sources/wikipedia-wifi]]); heavy background downloads ([[sources/ms-support-fix-wifi]]); distance and poor links between hops ([[sources/ms-tracert]]).
- **How to check:** `ping` shows round-trip time and packet loss ([[sources/ms-ping]]). `tracert` shows the delay at each hop; `pathping` shows loss per hop ([[sources/ms-tracert]]). Test the router with another device ([[sources/ms-support-fix-wifi]]).
- **Remedy:** Move closer to the router and remove obstructions. Stop high-bandwidth background apps. Change Wi-Fi band or channel. Use Ethernet ([[sources/ms-support-fix-wifi]], [[sources/wikipedia-wifi]]).
- **Terms:** Bandwidth = how much data per second; latency = how long data takes to travel ([[sources/wikipedia-computer-network]]).

## 8. Captive portal (hotel or public Wi-Fi)

- **Symptom:** Connected to Wi-Fi, but pages do not load or show security warnings, until you log in ([[sources/wikipedia-captive-portal]]).
- **Likely cause:** The network blocks traffic until you complete a login, payment or terms page ([[sources/wikipedia-captive-portal]]).
- **How to check:** Wait for the device's sign-in prompt. Secure (HTTPS) pages fail before login because they cannot be redirected ([[sources/wikipedia-captive-portal]]).
- **Remedy:** Open the login page and accept the terms. An HTTP (not HTTPS) address can trigger the redirect (synthesis: [[sources/wikipedia-captive-portal]]).

## 9. Wrong proxy or VPN interference

- **Symptom:** Some or all sites fail even though the network looks connected; logins break ([[sources/wikipedia-proxy-server]], [[sources/ms-support-fix-wifi]]).
- **Likely cause:** A manual proxy setting that is wrong or no longer exists ([[sources/ms-support-fix-wifi]]); a proxy that breaks authentication or is blocked by sites ([[sources/wikipedia-proxy-server]]); a VPN that sends all traffic through the VPN server ([[sources/wikipedia-vpn]]).
- **How to check:** Look at the proxy settings in the OS and browser ([[sources/wikipedia-proxy-server]]). Disconnect the VPN and test again (synthesis: [[sources/wikipedia-vpn]]).
- **Remedy:** "Turn off any manual proxy settings." ([[sources/ms-support-fix-wifi]]) Disconnect or reconfigure the VPN; if it allows split tunneling, normal Internet traffic can bypass it ([[sources/wikipedia-vpn]]). After a network reset, reinstall the VPN client ([[sources/ms-support-fix-wifi]]).

## Related

- [[concepts/web-request-journey]] - shows which step each issue breaks.
