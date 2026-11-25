---
url: https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c
title: Fix Wi-Fi connection issues in Windows
publisher: Microsoft Support
fetched: 2026-11-25
fetch_status: ok
---
# Fix Wi-Fi connection issues in Windows (Microsoft Support) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- Start with the network troubleshooter (Get Help app in Windows 11).
- Checks in page order:
  1. Wi-Fi is on.
  2. Airplane mode is off.
  3. Forget the network, then reconnect and re-enter the password.
  4. Restart modem and router: power off, "Wait at least 30 seconds or so", power on.
  5. Try the other frequency band (2.4 GHz or 5 GHz).
  6. Try the same network on another device.
  7. Run as administrator, in order: `netsh winsock reset`, `netsh int ip reset`, `ipconfig /release`, `ipconfig /renew`, `ipconfig /flushdns`.
  8. Reinstall the network adapter driver (Device Manager), especially after a recent update.
  9. Ping the default gateway. If no reply, connect directly to the modem with an Ethernet cable to test.
  10. Turn off adapter power saving.
  11. Install Windows updates. 12. Restart the PC.
  13. Network reset is the last step; VPN client software may need reinstalling afterward.
- Slow speed: move closer to the router, remove obstructions, stop heavy background downloads, test the router with another device.
- Frequent drops: set power saving to maximum performance, change the router channel.
- No Internet: toggle Wi-Fi, flush DNS and renew IP, "Turn off any manual proxy settings", check for a 169.254.x.x address (DHCP may be off on the router), check that a DNS server is listed and can be pinged.
- Authentication failures: check the password, reboot or reset the router, update its firmware.
- The page does not cover IP conflicts or VPN repair steps.
