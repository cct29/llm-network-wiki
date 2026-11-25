---
title: Wi-Fi vs Ethernet
type: concept
sources: [wikipedia-wifi, wikipedia-computer-network, mdn-how-internet-works, cisco-networking-basics, ms-support-fix-wifi]
updated: 2026-11-25
---
# Wi-Fi vs Ethernet

## Two ways to connect

- Devices connect by cable, usually Ethernet, or by radio, for example Wi-Fi ([[sources/mdn-how-internet-works]]).
- Ethernet is the IEEE 802.3 standard; it uses twisted-pair copper or optical fiber ([[sources/wikipedia-computer-network]]).
- Wi-Fi is the family of IEEE 802.11 wireless standards ([[sources/wikipedia-wifi]]).
- An access point connects wireless devices to the wired LAN ([[sources/wikipedia-wifi]], [[sources/cisco-networking-basics]]).

## Comparison

| | Ethernet (wired) | Wi-Fi (wireless) | Source |
|---|---|---|---|
| Reliability | Very low error rate | Subject to "significant interference"; best-effort | [[sources/wikipedia-wifi]] |
| Speed | Consistent | High peak speed only at close range with suitable hardware; drops with distance and sharing | [[sources/wikipedia-wifi]] |
| Range | Length of the cable | About 20 m indoors per access point | [[sources/wikipedia-wifi]] |
| Mobility | Fixed place | Move freely within range | [[sources/mdn-how-internet-works]] |
| Sharing | Switch forwards frames only to the right port | One transmitter per channel at a time; devices share bandwidth | [[sources/wikipedia-computer-network]], [[sources/wikipedia-wifi]] |

## Wi-Fi frequency bands

- 2.4 GHz: longer range, less capacity, more crowded ([[sources/wikipedia-wifi]]).
- 5 GHz: shorter range (walls absorb it more), more capacity, more non-overlapping channels ([[sources/wikipedia-wifi]]).
- 6 GHz: added in newer Wi-Fi generations ([[sources/wikipedia-wifi]]).
- "In general, lower frequencies have longer range but have less capacity." ([[sources/wikipedia-wifi]])

## What weakens Wi-Fi

- Distance from the access point ([[sources/wikipedia-wifi]]).
- Walls, pillars, metal (such as rebar in concrete) and appliances ([[sources/wikipedia-wifi]]).
- Interference on 2.4 GHz from microwave ovens, cordless phones and Bluetooth ([[sources/wikipedia-wifi]]).
- Crowded channels, for example in apartment buildings. In 2.4 GHz, only channels 1, 6 and 11 do not overlap (North America) ([[sources/wikipedia-wifi]]).

## Security

- Certified Wi-Fi equipment must support WPA and WPA2 encryption ([[sources/wikipedia-wifi]]).

## Rule of thumb for troubleshooting

- If Wi-Fi is unreliable, test with an Ethernet cable. If the cable works, the problem is the wireless link (synthesis: [[sources/wikipedia-wifi]], [[sources/ms-support-fix-wifi]]). See [[troubleshooting/common-issues]].

## Related

- [[concepts/network-devices]]
- [[concepts/captive-portal]]
