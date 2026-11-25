---
url: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig
title: ipconfig
publisher: Microsoft Learn
fetched: 2026-11-25
fetch_status: ok
---
# ipconfig (Microsoft Learn) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- ipconfig shows the current TCP/IP configuration and refreshes DHCP and DNS settings. Without parameters it shows IPv4 and IPv6 addresses, subnet mask and default gateway for all adapters.
- `/all`: full TCP/IP configuration for all adapters.
- `/release`: sends DHCPRELEASE and drops the current DHCP address.
- `/renew`: renews the DHCP configuration. Works only on adapters set to get an address automatically.
- `/flushdns`: clears the DNS client resolver cache. Useful in DNS troubleshooting to discard negative (failed) cache entries.
- `/displaydns`: shows the DNS client resolver cache, including entries from the local Hosts file.
- `/registerdns`: starts manual dynamic DNS registration.
- Most useful on computers that get an address automatically: it shows whether the values came from DHCP, "Automatic Private IP Addressing (APIPA)", or an alternate configuration.
