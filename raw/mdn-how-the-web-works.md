---
url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works
title: How the web works
publisher: MDN Web Docs (Mozilla)
fetched: 2026-11-25
fetch_status: ok
---
# How the web works (MDN) - extract

Faithful extract in own words. Short quotes are in quotation marks.

- Computers on the Internet are clients (user devices with a web browser) and servers (computers that store web pages, sites or apps).
- TCP/IP are protocols that "define how data should travel across the internet".
- DNS "is like an address book for websites".
- HTTP is an application protocol: a language for clients and servers to talk to each other.
- Steps when you type a web address:
  1. The browser asks the DNS server for the real address (IP address) of the server.
  2. The browser sends an HTTP request to the server. All data goes over the internet connection using TCP/IP.
  3. If the server approves, it sends "200 OK" and then the files as small chunks called packets.
  4. The browser assembles the packets into the complete page and shows it.
- An IP address looks like `192.0.2.172`. Big sites run on many servers, so the IP address can vary by location.
- A packet has a header (client and server IP address, packet number, total number of packets) and a payload (the data).
- Packets are used because a dropped or damaged packet can be requested again on its own. Packets can arrive out of order; the headers let the client reorder them.
- HTTP uses verbs. GET is the normal request method.
- Status codes: 200 success, 301 moved permanently, 400 server cannot process the request, 403 access refused, 404 not found, 503 server problem.
- HTTPS is "a secure version of HTTP" that stops others from reading data in transit.
- URL parts: protocol (`https`), domain name, subdomain, path.
