# IKEv1 and legacy interoperability

RFC 9395 deprecates IKEv1 and moves RFC 2407/2408/2409 to Historic. Only support explicit compatibility with a documented peer and risk policy; distinguish phase 1 IKE and phase 2 Quick Mode IPsec. Main/Aggressive Mode, XAuth and IKEv1 Mode Config are IKEv1 mechanisms; PSK authentication is supported by both IKE versions. IKEv2 uses its own AUTH/EAP and Configuration Payload mechanisms (RFC 7296 sections 2.15, 2.16 and 3.15). Do not infer the IKE version from the use of PSK or assume XAuth/Mode Config interoperability with IKEv2. Do not enable Aggressive Mode or weak proposals just to make a connection succeed; surface policy conflict. Verify target release/plugin supports IKEv1 and selected authentication.

Verify the actual selected version and [primary sources](official-sources.md).
