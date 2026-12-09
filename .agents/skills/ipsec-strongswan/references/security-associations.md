# SA installation, traffic selectors and modes

Validate configured vs negotiated selectors including narrowing, IP family, address/protocol/port restrictions, transport vs tunnel mode and routing. A route must not override negotiated protection. Keep inbound and outbound SA and policies consistent; handle partial install, deletes, collision and replay-window policy. Inspect kernel XFRM policy/state or actual userspace SAD/SPD, not only swanctl output. Support route-based or policy-based integration only if selected backend supports it.

Verify the actual selected version and [primary sources](official-sources.md).
