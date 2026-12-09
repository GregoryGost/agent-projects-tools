# DoT and authentication profiles

RFC 7858 and RFC 8310 define DoT and usage profiles; use strict authenticated policy when required, not opportunistic downgrade. Verify DNS server name/certificates or explicitly configured trust, TCP length framing, connection reuse and timeout/close. Port 853 is conventional, not universal authorization. If bootstrapping with IP, preserve configured authentication identity/SNI as applicable; do not disable certificate checks or silently use plain UDP on error.

Verify the actual selected version and [primary sources](official-sources.md).
