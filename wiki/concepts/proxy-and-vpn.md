---
title: Proxy servers and VPNs
type: concept
sources: [wikipedia-proxy-server, wikipedia-vpn, ms-support-fix-wifi]
updated: 2026-11-25
---
# Proxy servers and VPNs

Both put something in the middle of your traffic. Both have real uses, and both can cause "the Internet does not work" problems (synthesis: [[sources/wikipedia-proxy-server]], [[sources/wikipedia-vpn]], [[sources/ms-support-fix-wifi]]).

## Proxy server

- A proxy is a middleman between your device and the server you want ([[sources/wikipedia-proxy-server]]).
- A forward proxy passes your requests to outside systems. A transparent proxy intercepts traffic without any setting on your device ([[sources/wikipedia-proxy-server]]).
- Windows, macOS, Android and browsers can be set to use a web proxy ([[sources/wikipedia-proxy-server]]).
- Organizations use proxies to filter content and to cache pages ([[sources/wikipedia-proxy-server]]).
- A badly set proxy can break logins, and some websites block known proxy addresses ([[sources/wikipedia-proxy-server]]).
- For "no Internet" problems, Microsoft advises: "Turn off any manual proxy settings." ([[sources/ms-support-fix-wifi]])

## VPN (virtual private network)

- A VPN extends a private network across a public one, such as the Internet, using tunneling and encryption ([[sources/wikipedia-vpn]]).
- Encryption keeps data private from outsiders, including the ISP ([[sources/wikipedia-vpn]]).
- Without split tunneling, traffic generally goes through the VPN server. With split tunneling, normal Internet traffic can bypass it. Not every VPN allows split tunneling ([[sources/wikipedia-vpn]]).
- Split tunneling can cause DNS leaks ([[sources/wikipedia-vpn]]).
- The VPN provider can still see user activity ([[sources/wikipedia-vpn]]).
- After a Windows network reset, VPN client software may need reinstalling ([[sources/ms-support-fix-wifi]]).

## Related

- [[troubleshooting/common-issues]] - "wrong proxy or VPN interference".
- [[concepts/dns]]
