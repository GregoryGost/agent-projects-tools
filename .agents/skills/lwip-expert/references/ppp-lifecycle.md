# PPP PCB ownership and teardown

Read ppp.h/pppapi.h and actual selected link implementation. Create/configure/connect in correct context (thread-safe wrappers if enabled), keep callback context valid; distinguish status callback with error/down from final resource free. ppp_close can be asynchronous; wait for required dead phase/status before freeing according to selected API. Stop producer/link/timers, reject old session callbacks, remove routes/DNS as policy requires. Test repeated connect/close and errors mid-negotiation.

Verify the actual selected version and [primary sources](official-sources.md).
