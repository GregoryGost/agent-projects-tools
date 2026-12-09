# WireGuard protocol and cryptokey routing

Use official protocol and implementation for Noise-based handshake, ephemeral session keys, replay protection and transport encryption. Device contains peers and cryptokey routing; peer public identity is not endpoint address. Peer endpoint can roam after authenticated traffic. Do not modify protocol crypto or add TCP framing as a standard interoperable equivalent; any separate transport encapsulation is a distinct, explicitly approved interoperability design.

Verify the actual selected version and [primary sources](official-sources.md).
