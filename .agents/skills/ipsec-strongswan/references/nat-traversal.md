# NAT-T, UDP demultiplexing and liveness

For conventional IKE UDP 500/4500 and ESP encapsulation, validate selected peer port/config and socket demux: on NAT-T IKE uses a four-byte zero Non-ESP marker, ESP uses nonzero SPI; keepalive has its own format. Do not treat all UDP 4500 data as IKE or drop legitimate ESP. Custom ports and first packet behavior vary by release. NAT keepalive maintains a mapping, DPD/INFORMATIONAL tests peer liveness; neither proves payload flow. Protect/bind actual outer sockets according to platform; handle NAT rebinding and endpoint updates.

Verify the actual selected version and [primary sources](official-sources.md).
