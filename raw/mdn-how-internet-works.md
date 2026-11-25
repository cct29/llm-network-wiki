---
url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/How_does_the_Internet_work
title: How does the Internet work?
publisher: MDN Web Docs (Mozilla)
fetched: 2026-11-25
fetch_status: ok
---
# How does the Internet work? (MDN) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- The Internet is a very large network of computers that talk to each other. It is "the backbone of the Web".
- The Internet is infrastructure. The Web is a service on top of it. Email and IRC are other services.
- Two computers connect by cable (usually Ethernet) or wirelessly (Wi-Fi, Bluetooth). The article says wireless networks "work the same".
- Direct cabling does not scale: 10 computers fully meshed need 45 cables.
- A switch is a small special computer that forwards messages to the right recipient, "like a signaler at a railway station". With a switch, 10 computers need 10 cables.
- Switches use MAC addresses. MAC addresses are usually set by the manufacturer, but software can change them. A switch learns which port each MAC address is on. If it does not know the recipient, it sends the message out of all other ports.
- Switches alone cannot scale to the whole Internet.
- Routers join networks and use IP addresses, for example `142.250.190.78`. A device gets its IP address when it connects to a network. Addresses on one network share a prefix. A router can keep one forwarding rule for a whole group of addresses.
- A device can keep its IP address when it moves between Wi-Fi access points in the same switched network. Routers still need MAC addresses to deliver to the next device.
- A modem connects the home network to the telephone infrastructure and converts the information both ways.
- A home "router" is often a switch, router and modem in one box.
- An ISP is a company that runs linked routers and can reach other ISPs' routers. Messages go through the network of ISP networks to the destination network.
- A domain name is a human-readable alias for an IP address. IP addresses can change.
- Intranets are private networks for members of one organization. Extranets open part of a private network to other organizations.
