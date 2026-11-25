---
title: Network basics (LAN, WAN, Internet)
type: concept
sources: [cisco-networking-basics, wikipedia-computer-network, mdn-how-internet-works, mdn-how-the-web-works]
updated: 2026-11-25
---
# Network basics: LAN, WAN, Internet

## What is a network?

- A network connects computers, phones, printers and other devices so they can exchange data ([[sources/cisco-networking-basics]]).
- Technically, a computer network is a group of communicating "hosts" that exchange data using protocols (agreed rules) and networking hardware ([[sources/wikipedia-computer-network]]).
- Each host has a network address. People use names instead, and a name service such as DNS maps names to addresses ([[sources/wikipedia-computer-network]]). See [[concepts/ip-addressing]] and [[concepts/dns]].
- Devices connect with cables (usually Ethernet) or wirelessly (Wi-Fi, Bluetooth) ([[sources/mdn-how-internet-works]]). See [[concepts/wifi-vs-ethernet]].

## Packets

- Most modern networks are packet-switched: data travels in small pieces called packets ([[sources/wikipedia-computer-network]]).
- A packet has a header (addresses, packet number, total number of packets) and a payload (the data itself) ([[sources/mdn-how-the-web-works]]).
- Packets can arrive out of order. The receiver uses the headers to put them back in order. A lost packet can be sent again on its own ([[sources/mdn-how-the-web-works]]).

## Network sizes

| Type | What it covers | Source |
|---|---|---|
| PAN (personal area network) | Devices around one person, about 10 m (USB, Bluetooth) | [[sources/wikipedia-computer-network]] |
| LAN (local area network) | "a limited geographical area"; a home network is one example | [[sources/wikipedia-computer-network]], [[sources/mdn-how-internet-works]] |
| WAN (wide area network) | "a large geographic area such as a city, country"; often uses carriers' lines | [[sources/wikipedia-computer-network]] |
| Internet | The largest network of networks, worldwide, built on TCP/IP | [[sources/wikipedia-computer-network]] |

- LANs are usually faster than WANs ([[sources/wikipedia-computer-network]]).
- An intranet is a private network for one organization. An extranet gives outside partners limited access to it ([[sources/mdn-how-internet-works]], [[sources/wikipedia-computer-network]]).

## The Internet vs the Web

- The Internet is a huge network of networks. Internet Service Providers (ISPs) run linked routers and connect to other ISPs; messages cross this network of ISP networks to the destination ([[sources/mdn-how-internet-works]]).
- The Internet is the infrastructure. The Web is one service on top of it. Email is another ([[sources/mdn-how-internet-works]]).

## Related

- [[concepts/network-devices]] - the boxes that build a network.
- [[concepts/layered-models]] - how the rules are organized.
- [[concepts/web-request-journey]] - a full example.
