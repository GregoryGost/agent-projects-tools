# pbuf chains, refs and custom buffers

Distinguish len (segment) from tot_len (remaining chain data) and payload from allocation/headroom; do not assume contiguous packet. pbuf_ref retains, pbuf_free releases refs and possibly chain; pbuf_cat and pbuf_chain have different reference contracts. Check PBUF_RAM/POOL/ROM/REF and PBUF_NEEDS_COPY for actual port. Custom pbuf free callback releases external storage only at last ref; never recycle pooled DMA/foreign memory early. Explicitly document input/send callback ownership and allocation failure. Test chained, short, ref-shared and rejected buffers.

Verify the actual selected version and [primary sources](official-sources.md).
