# Socket, FD and goroutine ownership

Trace who opens, protects/binds, duplicates, transfers and closes every socket/TUN. Stop producers, wake ReceiveFunc and TUN reads via documented close path, wait for worker completion, release queue buffers and event channels exactly once. Go context cancellation alone does not stop blocked native calls. Test failed init, Close during load, repeated reconnect, and session-switch races; compare goroutines/FDs to baseline.

Verify the actual selected version and [primary sources](official-sources.md).
