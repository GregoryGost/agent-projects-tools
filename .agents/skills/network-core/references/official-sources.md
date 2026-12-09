# Primary sources and version boundaries

The following sources establish the protocol/platform contracts or are the primary lookup points for project-specific details. Confirm the selected release, applicable RFC updates/errata, platform and build options before relying on any API or normative statement. A moving upstream branch is not a compatibility guarantee. The skill does not select dependency versions or install tools.

- [RFC 791](https://www.rfc-editor.org/rfc/rfc791), [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122), [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812), [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200): IPv4/IPv6 host and router processing; RFC 8200 replaces RFC 2460. Check subsequent updates, including IPv6 extension/fragment handling.
- [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293): TCP byte stream, state, segments and MSS (obsoletes RFC 793 and 6691 among others); [RFC 768](https://www.rfc-editor.org/rfc/rfc768), [RFC 8085](https://www.rfc-editor.org/rfc/rfc8085): UDP and congestion/application guidance.
- [RFC 792](https://www.rfc-editor.org/rfc/rfc792), [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443), [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861), [RFC 826](https://www.rfc-editor.org/rfc/rfc826): ICMP, IPv6 ND, ARP.
- [RFC 1191](https://www.rfc-editor.org/rfc/rfc1191), [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201), [RFC 8899](https://www.rfc-editor.org/rfc/rfc8899): IPv4/IPv6 PMTUD and datagram PLPMTUD; verify full applicable transport contract.
- [RFC 4787](https://www.rfc-editor.org/rfc/rfc4787), [RFC 5382](https://www.rfc-editor.org/rfc/rfc5382), [RFC 7857](https://www.rfc-editor.org/rfc/rfc7857): NAT behavior and updates; not all devices conform.
- [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632): CIDR and longest-prefix routing.
- [Linux socket(7)](https://man7.org/linux/man-pages/man7/socket.7.html), [ip(7)](https://man7.org/linux/man-pages/man7/ip.7.html), [epoll(7)](https://man7.org/linux/man-pages/man7/epoll.7.html): Linux-specific contracts.
- [Linux TUN/TAP](https://docs.kernel.org/networking/tuntap.html): packet formats, PI flag, multiqueue; [segmentation offloads](https://docs.kernel.org/networking/segmentation-offloads.html): offload semantics. Consult target kernel/OS docs for differences.
- Research scope: RFC 9293/8200/1812/8085/8899 and Linux TUN/TAP were retrieved; not every listed RFC section, erratum or platform API was exhaustively audited. Treat additional links as authoritative lookup points, not proof of an untested target.
