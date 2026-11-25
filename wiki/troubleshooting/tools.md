---
title: Network troubleshooting tools
type: troubleshooting
sources: [ms-ipconfig, man7-ip, wikipedia-ifconfig, ms-ping, man7-ping, wikipedia-ping, wikipedia-subnet, ms-tracert, wikipedia-traceroute, ms-nslookup, wikipedia-dig, ms-netstat, man7-ss, ms-support-fix-wifi]
updated: 2026-11-25
---
# Network troubleshooting tools

## Quick reference

| Task | Windows | Linux | macOS | Sources |
|---|---|---|---|---|
| Show my IP settings | `ipconfig` / `ipconfig /all` | `ip addr`, `ip route` | `ifconfig` (view only) | [[sources/ms-ipconfig]], [[sources/man7-ip]], [[sources/wikipedia-ifconfig]] |
| Test reachability | `ping <host>` | `ping -c 4 <host>` | `ping <host>` | [[sources/ms-ping]], [[sources/man7-ping]], [[sources/wikipedia-ping]] |
| Show the path | `tracert <host>` | `traceroute <host>` | `traceroute <host>` | [[sources/ms-tracert]], [[sources/wikipedia-traceroute]] |
| Test DNS | `nslookup <name>` | `dig <name>` (or `nslookup`) | `dig <name>` (or `nslookup`) | [[sources/ms-nslookup]], [[sources/wikipedia-dig]] |
| List connections and ports | `netstat -an` | `ss -t -a` | Not covered by current sources | [[sources/ms-netstat]], [[sources/man7-ss]] |

## ipconfig / ip / ifconfig - "What are my settings?"

- `ipconfig` shows IPv4 and IPv6 address, subnet mask and default gateway for each adapter. `/all` shows everything, including DHCP and DNS servers ([[sources/ms-ipconfig]]).
- `ipconfig /release` and `ipconfig /renew` drop and renew the DHCP address. `ipconfig /flushdns` clears the DNS cache ([[sources/ms-ipconfig]]).
- `ipconfig` also shows if the address came from APIPA (169.254.x.x) ([[sources/ms-ipconfig]]).
- Linux: `ip addr` shows addresses on all interfaces. `ip route` shows the routing table. `ip neigh` shows the ARP table ([[sources/man7-ip]]).
- The default gateway is the router for traffic that leaves the subnet, so it appears in the routing table as the default route (synthesis: [[sources/man7-ip]], [[sources/wikipedia-subnet]]).
- `ifconfig` is the older Unix tool. Linux distributions deprecate it in favor of `ip`. On macOS it still shows interfaces, but you should not change settings with it ([[sources/wikipedia-ifconfig]]).

## ping - "Can I reach it?"

- ping sends ICMP echo requests and shows the replies with round-trip time ([[sources/ms-ping]], [[sources/wikipedia-ping]]).
- It reports packet loss and min/avg/max times ([[sources/wikipedia-ping]]).
- Windows sends 4 requests by default; `-t` pings until you press CTRL+C ([[sources/ms-ping]]).
- Linux ping keeps sending, one packet per second, until you press Ctrl+C; `-c 4` stops after 4 packets. At the end it prints round-trip times and packet loss ([[sources/man7-ping]]).
- "Request timed out" means no reply within the wait time (default 4 s on Windows) ([[sources/ms-ping]]).
- Key tip: if ping by IP works but ping by name fails, suspect name resolution (DNS) ([[sources/ms-ping]]).
- Sample reply: `Reply from 192.168.239.132: bytes=32 time=101ms TTL=124` ([[sources/ms-ping]]).

## tracert / traceroute - "Where does it stop?"

- Shows each router (hop) on the path and the delay to it ([[sources/ms-tracert]], [[sources/wikipedia-traceroute]]).
- It works by sending packets with TTL 1, 2, 3 and so on. Each router that drops a packet at TTL 0 sends back an ICMP "time exceeded" message ([[sources/ms-tracert]], [[sources/wikipedia-traceroute]]).
- A `*` means no reply in time. Some routers never reply, so a few `*` rows do not always mean a fault ([[sources/ms-tracert]], [[sources/wikipedia-traceroute]]).
- Windows default: 30 hops; `/d` skips name lookups and is faster ([[sources/ms-tracert]]).
- Windows `tracert` uses ICMP; Linux/macOS `traceroute` uses UDP by default ([[sources/wikipedia-traceroute]]).
- For loss per hop: `pathping` (Windows) or `mtr` ([[sources/ms-tracert]], [[sources/wikipedia-traceroute]]).

## nslookup / dig - "Does the name resolve?"

- `nslookup example.com` asks the default DNS server. `nslookup example.com 1.1.1.1` asks the server at 1.1.1.1 ([[sources/ms-nslookup]]).
- Error meanings: "Nonexistent domain" = name does not exist; "timed out" = server did not answer; "No response from server" = no DNS service there ([[sources/ms-nslookup]]).
- `dig example.com` asks the system's resolver. `dig @server name type` asks a chosen server for one record type ([[sources/wikipedia-dig]]).
- dig is newer and more capable, but both tools are in use ([[sources/wikipedia-dig]]).

## netstat / ss - "What is connected or listening?"

- `netstat -a` lists connections and listening ports; `-n` shows numbers; `-o` adds the process ID ([[sources/ms-netstat]]).
- `netstat -r` shows the routing table ([[sources/ms-netstat]]).
- States: LISTEN (waiting), ESTABLISHED (connected), TIME_WAIT and others ([[sources/ms-netstat]]).
- Linux `ss` shows similar data: `-t` TCP, `-u` UDP, `-l` listening, `-n` numeric, `-p` process; `ss -t -a` shows all TCP sockets ([[sources/man7-ss]]).

## Windows reset commands (run as administrator)

- In this order: `netsh winsock reset`, `netsh int ip reset`, `ipconfig /release`, `ipconfig /renew`, `ipconfig /flushdns` ([[sources/ms-support-fix-wifi]]).

## Related

- [[troubleshooting/bottom-up-method]]
- [[troubleshooting/common-issues]]
