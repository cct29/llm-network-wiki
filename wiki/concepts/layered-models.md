---
title: Layered models (OSI and TCP/IP)
type: concept
sources: [wikipedia-osi-model, wikipedia-internet-protocol-suite, rfc1180-tcpip-tutorial, wikipedia-dns, ciscopress-troubleshooting-methods]
updated: 2026-11-25
---
# Layered models: OSI and TCP/IP

## Why layers?

- Networking is split into layers. Each layer does one job and uses the layer below it ([[sources/rfc1180-tcpip-tutorial]]).
- When data is sent, it moves down the layers and each layer wraps it with its own header. On receipt, it moves up and each layer removes its header ([[sources/rfc1180-tcpip-tutorial]]). This wrapping is called encapsulation ([[sources/wikipedia-internet-protocol-suite]]).
- IP hides the physical network from applications. A new kind of network needs only a new driver below IP ([[sources/rfc1180-tcpip-tutorial]]).

## OSI model (7 layers) - a reference model

| # | Layer | Job (simple) | Examples | Unit | Source |
|---|---|---|---|---|---|
| 7 | Application | Network services for apps | HTTP, SMTP | data | [[sources/wikipedia-osi-model]] |
| 6 | Presentation | Formats, encryption, compression | TLS | - | [[sources/wikipedia-osi-model]] |
| 5 | Session | Opens and closes sessions | - | - | [[sources/wikipedia-osi-model]] |
| 4 | Transport | Delivery between hosts, reliability | TCP, UDP | segment | [[sources/wikipedia-osi-model]] |
| 3 | Network | Addresses and routes across networks | IP | packet | [[sources/wikipedia-osi-model]] |
| 2 | Data link | Frames between neighbors, error detection | Ethernet, Wi-Fi | frame | [[sources/wikipedia-osi-model]] |
| 1 | Physical | Bits as electrical, radio or light signals | Ethernet cable signals, radio | bit | [[sources/wikipedia-osi-model]] |

- OSI is a framework for teaching and documentation, not a protocol you install ([[sources/wikipedia-osi-model]]).

## TCP/IP model (4 layers) - what the Internet uses

| TCP/IP layer | Matches OSI | Examples | Source |
|---|---|---|---|
| Application | 5, 6, 7 | HTTP, DHCP, SMTP | [[sources/wikipedia-internet-protocol-suite]] |
| Transport | 4 | TCP, UDP, QUIC | [[sources/wikipedia-internet-protocol-suite]] |
| Internet | 3 | IPv4, IPv6, ICMP | [[sources/wikipedia-internet-protocol-suite]] |
| Link | 2 (and part of 1) | Ethernet, Wi-Fi, ARP | [[sources/wikipedia-internet-protocol-suite]], [[sources/wikipedia-osi-model]] |

- DNS also works at the application layer: it is a service that applications use, carried over UDP or TCP port 53 (synthesis: [[sources/wikipedia-internet-protocol-suite]], [[sources/wikipedia-dns]]).

- TCP/IP became the dominant standard. OSI remains the common teaching reference ([[sources/wikipedia-osi-model]]).

## Why beginners care

- The layers give an order for troubleshooting: check the cable and signal first, then addresses, then names and apps ([[sources/ciscopress-troubleshooting-methods]]). See [[troubleshooting/bottom-up-method]].

## Related

- [[concepts/ports-tcp-udp]]
- [[concepts/ip-addressing]]
- [[concepts/mac-addresses-and-arp]]
