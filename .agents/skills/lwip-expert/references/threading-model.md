# NO_SYS, core thread and locking

NO_SYS uses a single mainloop and raw API; schedule input and sys_check_timeouts in permitted context, not arbitrary concurrent IRQ calls. In threaded mode use tcpip_input/tcpip_callback or documented core locking; implement LWIP_ASSERT_CORE_LOCKED where applicable. Core-locking configuration does not make every callback/API reentrant. No blocking on application thread waiting for core callback while holding lock; handle mailbox full and shutdown. Test with actual scheduler and assertions.

Verify the actual selected version and [primary sources](official-sources.md).
