---
title: Ports, TCP and UDP
type: concept
sources: [wikipedia-port, rfc1180-tcpip-tutorial, wikipedia-internet-protocol-suite, ms-tcpip-connectivity, wikipedia-dns, wikipedia-dhcp]
updated: 2026-11-25
---
# Ports, TCP and UDP

## Ports

- An IP address finds the device. A port number finds the program or service on that device ([[sources/wikipedia-port]], [[sources/rfc1180-tcpip-tutorial]]).
- Port numbers are 16-bit: 0 to 65535 ([[sources/wikipedia-port]]).
- Ports 0-1023 are "well-known ports" for common services ([[sources/wikipedia-port]]).
- A socket is the combination of protocol, IP address and port ([[sources/wikipedia-port]]).
- TCP and UDP have separate port spaces ([[sources/rfc1180-tcpip-tutorial]]).
- Firewalls often allow or block traffic by port number ([[sources/wikipedia-port]]).

## Common ports

| Port | Service | Source |
|---|---|---|
| 22 | SSH (remote login) | [[sources/wikipedia-port]] |
| 25 | SMTP (email sending) | [[sources/wikipedia-port]] |
| 53 | DNS (UDP, TCP for large answers) | [[sources/wikipedia-port]], [[sources/wikipedia-dns]] |
| 67 / 68 | DHCP server / client (UDP) | [[sources/wikipedia-dhcp]] |
| 80 | HTTP | [[sources/wikipedia-port]] |
| 443 | HTTPS | [[sources/wikipedia-port]] |

## TCP vs UDP

| | TCP | UDP | Source |
|---|---|---|---|
| Connection | Connection-oriented: handshake first | Connectionless | [[sources/rfc1180-tcpip-tutorial]], [[sources/wikipedia-internet-protocol-suite]] |
| Delivery | Guaranteed; retransmits lost data | "does not guarantee delivery"; best-effort | [[sources/rfc1180-tcpip-tutorial]], [[sources/wikipedia-internet-protocol-suite]] |
| Data form | Byte stream | Separate messages (datagrams) | [[sources/rfc1180-tcpip-tutorial]] |
| Typical use | Web pages (HTTP/HTTPS), email | DNS queries, DHCP | [[sources/wikipedia-port]], [[sources/wikipedia-dns]], [[sources/wikipedia-dhcp]] |

- Teaching aid (not from a source; the facts behind it are cited in the table above): TCP is like a phone call - you connect first, and both sides confirm what they heard. UDP is like posting postcards - quick, but with no delivery receipt. Based on [[sources/rfc1180-tcpip-tutorial]].

## How a TCP connection starts and ends

- A TCP session starts with a three-way handshake, transfers data, and ends with a four-way close ([[sources/ms-tcpip-connectivity]]).
- If no answer comes, TCP sends the data again. A lost connection request (SYN) is retried 3 times by default on Windows ([[sources/ms-tcpip-connectivity]]).
- A reset (RST) ends a connection abruptly ([[sources/ms-tcpip-connectivity]]).
- If a UDP packet reaches a closed port, the receiver answers with an ICMP "Port Unreachable" message ([[sources/ms-tcpip-connectivity]]).

## Related

- [[concepts/layered-models]] - TCP and UDP are the transport layer.
- [[concepts/nat]] - NAT rewrites ports.
- [[troubleshooting/tools]] - `netstat` and `ss` list open ports.
