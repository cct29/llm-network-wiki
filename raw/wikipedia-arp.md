---
url: https://en.wikipedia.org/wiki/Address_Resolution_Protocol
title: Address Resolution Protocol
publisher: Wikipedia
fetched: 2026-11-25
fetch_status: ok
---
# Address Resolution Protocol (Wikipedia) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- ARP is for "discovering the link layer address, such as a MAC address" that belongs to an internet-layer address, usually IPv4.
- A host broadcasts a request for an IP address; "the node with that IP address replies with its MAC address."
- Hosts keep an "ARP cache" of IP-to-MAC mappings, so they can skip new requests.
- ARP probe: before an IPv4 host uses an address, it "must test to see if the address is already in use". RFC 5227 defines this as "IPv4 Address Conflict Detection".
- Gratuitous ARP is an unsolicited announcement that updates other hosts' caches; it "is not intended to solicit a reply".
- IPv6 does not use ARP; "the functionality of ARP is provided by the Neighbor Discovery Protocol."
