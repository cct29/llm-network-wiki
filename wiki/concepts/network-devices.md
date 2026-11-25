---
title: Network devices (NIC, switch, router, access point, modem)
type: concept
sources: [wikipedia-computer-network, mdn-how-internet-works, cisco-networking-basics, wikipedia-wifi]
updated: 2026-11-25
---
# Network devices

| Device | What it does | Works with | Source |
|---|---|---|---|
| NIC (network interface controller, "network card") | Connects one computer to the network medium (cable or radio). Each Ethernet NIC has a MAC address. | MAC address | [[sources/wikipedia-computer-network]] |
| Switch | Connects devices inside one local network and forwards each frame only to the port of the destination MAC address. | MAC address | [[sources/wikipedia-computer-network]], [[sources/mdn-how-internet-works]] |
| Router | Connects different networks and forwards packets between them with a routing table. Shares one Internet connection and "chooses the best route for data to travel". | IP address | [[sources/wikipedia-computer-network]], [[sources/cisco-networking-basics]] |
| Wireless access point (AP) | Lets devices join the network without cables; connects wireless devices to the wired LAN. | Wi-Fi radio | [[sources/cisco-networking-basics]], [[sources/wikipedia-wifi]] |
| Modem | Converts the network's digital signals to signals for the telephone or cable line, and back. | Provider line | [[sources/wikipedia-computer-network]], [[sources/mdn-how-internet-works]] |
| Firewall | Enforces security rules between an internal network and outside networks such as the Internet. | Rules (addresses, ports) | [[sources/wikipedia-computer-network]] |
| Hub (old) | A multiport repeater. Switches have mostly replaced hubs. | Signals | [[sources/wikipedia-computer-network]] |

## Key points

- A switch learns which port each MAC address is on. When it does not know the recipient, it sends the message out of all other ports ([[sources/mdn-how-internet-works]]).
- MDN compares a switch to "a signaler at a railway station" that forwards messages toward their recipients ([[sources/mdn-how-internet-works]]).
- Switches alone cannot scale to the whole Internet; routers join networks using IP address prefixes ([[sources/mdn-how-internet-works]]).
- The home "router" box is often a switch, router and modem in one device ([[sources/mdn-how-internet-works]]). Many also include a Wi-Fi access point (synthesis: [[sources/mdn-how-internet-works]], [[sources/cisco-networking-basics]]).
- Routers can also provide a firewall or a VPN ([[sources/cisco-networking-basics]]).

## Related

- [[concepts/mac-addresses-and-arp]]
- [[concepts/ip-addressing]]
- [[concepts/wifi-vs-ethernet]]
- [[concepts/network-basics]]
