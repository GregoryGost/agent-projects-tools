# Egress, credentials and authorization

For server-side fetches constrain scheme, authority, port and resolved destinations under the approved egress policy. Cover IPv4, IPv6, DNS changes and every redirect at connection time. Prevent credential forwarding across trust boundaries. Preserve TLS and hostname validation.

Use scoped workload credentials, rotation and least privilege. Ensure denied operations, errors, traces, dumps and metrics cannot expose tokens, presigned URLs, request bodies or sensitive identifiers. Recheck permissions on asynchronous effects when policy requires fresh authorization.
