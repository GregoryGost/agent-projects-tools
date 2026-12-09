# Linux namespaces, veth and bridges

Linux network namespaces isolate network devices, protocol stacks, routes, firewall and sockets. Use named namespaces and veth pairs only in authorized lab; assign unique names and scoped addresses, inspect links/routes/rules inside each namespace. Verify actual capabilities/user namespace and loopback state; do not move physical/shared interfaces. A named namespace deletion may not free live references/processes. Track PIDs and FD references, stop owned processes then delete only owned resources. Use alternatives on non-Linux targets.

Verify the actual selected version and [primary sources](official-sources.md).
