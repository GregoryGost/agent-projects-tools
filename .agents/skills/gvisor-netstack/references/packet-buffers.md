# PacketBuffer and buffer ownership

Trace PacketBuffer creator and ref ownership; IncRef/DecRef must balance per documented transfer, including clones and batches. Check what PacketBuffer.Clone, header views, data, buffer.Buffer/View and slice methods share in selected version; a ref does not imply write exclusivity. Never access a view after its owner releases or reuse pool memory while a packet references it. Release on drop, error and cancellation; successful transfer changes responsibility only according to actual API.

Verify the actual selected version and [primary sources](official-sources.md).
