# Userspace TCP/IP architecture

gVisor netstack can be integrated without runsc. Identify stack, network/transport protocol factories, NIC, link endpoint, addresses, route table and upper endpoints. Standalone netstack does not provide gVisor sandbox or kernel firewall guarantees automatically. Distinguish kernel interface, user packet channel, local sockets and actual network path. Verify selected revision, supported protocols and target Go version; do not assume public OS socket parity.

Verify the actual selected version and [primary sources](official-sources.md).
