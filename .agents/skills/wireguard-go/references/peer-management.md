# Configuration, UAPI and peer changes

Use actual revision's supported configuration API (UAPI or direct integration) and error responses. Distinguish update vs replace of peers/AllowedIPs, key removal, endpoint and keepalive; never log private key or preshared key from IPC output. Config updates may not be atomic across device and external routes; define safe ordering/rollback with policy gates. Remove stale peers/route contributions and old callbacks, validate actual effective state and fail without plaintext fallback.

Verify the actual selected version and [primary sources](official-sources.md).
