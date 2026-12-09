# IKEv1 and legacy interoperability

RFC 9395 deprecates IKEv1 and moves RFC 2407/2408/2409 to Historic. Only support explicit compatibility with a documented peer and risk policy; distinguish phase 1 IKE and phase 2 Quick Mode IPsec. Main/Aggressive Mode, PSK, XAuth and mode-config are distinct and not IKEv2 features. Do not enable Aggressive Mode or weak proposals just to make a connection succeed; surface policy conflict. Verify target release/plugin supports IKEv1 and selected authentication.

Verify the actual selected version and [primary sources](official-sources.md).
