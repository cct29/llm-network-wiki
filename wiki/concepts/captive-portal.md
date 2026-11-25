---
title: Captive portals
type: concept
sources: [wikipedia-captive-portal]
updated: 2026-11-25
---
# Captive portals

## Plain definition

- A captive portal is a web page shown to newly connected users of a Wi-Fi or wired network before they get full access ([[sources/wikipedia-captive-portal]]).
- Typical places: hotels, apartment houses, business centers and public Wi-Fi ([[sources/wikipedia-captive-portal]]).
- Typical purposes: log in, pay, accept terms of use, or fill a survey ([[sources/wikipedia-captive-portal]]).

## How it works

- The gateway blocks normal traffic until the user completes the portal ([[sources/wikipedia-captive-portal]]).
- It sends web traffic to the portal by HTTP redirect, or the DNS server answers every name with the portal's address ([[sources/wikipedia-captive-portal]]).
- Devices check for a portal by loading a vendor test URL. An unexpected answer means a portal is present, and the device opens the login page ([[sources/wikipedia-captive-portal]]).

## Why it confuses people

- HTTPS connections cannot be redirected without security warnings. So secure pages can fail with no explanation until you log in ([[sources/wikipedia-captive-portal]]).

## Related

- [[troubleshooting/common-issues]] - "captive portal" issue.
- [[concepts/wifi-vs-ethernet]]
