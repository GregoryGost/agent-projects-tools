# Routing security and route leaks

Restrict TCP peer reachability/authentication (TCP-AO/MD5 only as supported and approved), enforce import/export, explicit roles and prefix policy. RPKI origin validation requires trusted/available data and defined Valid/Invalid/NotFound policy; it does not validate entire AS path. Max-prefix is a chosen control policy, not mandatory numeric cap. Avoid test announcements outside isolated topology; redact auth and sensitive routes. Verify policy on both receive and advertised outputs.

Verify the actual selected version and [primary sources](official-sources.md).
