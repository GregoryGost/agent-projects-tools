# PPP over L2TP upstream scope

Upstream pppol2tp.c states L2TPv2 client LAC support, not LNS, L2TPv3, switching, multiple tunnels per UDP socket/multiple sessions per tunnel, or hidden AVPs. Verify exact fork/tag and PPPOL2TP_SUPPORT plus authentication flags. Separate control tunnel establishment, session, sequencing/retransmission and PPP; validate peer address/port and identifiers per actual implementation. L2TP does not encrypt PPP. No assumed support for unsupported roles or modes; test exact peer and network loss.

Verify the actual selected version and [primary sources](official-sources.md).
