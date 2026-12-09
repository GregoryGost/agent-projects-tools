# Stack APIs and architecture

lwIP exposes raw callback APIs, sequential netconn and socket API where configured. Select one suited to the port and ownership model; do not mix core and application contexts without documented dispatch. Raw callbacks execute in stack context and must not block. netconn/socket operations normally run in application threads in threaded mode; simultaneous access to one control block may need synchronization. Inspect actual opt.h, lwipopts.h and selected API flags.

Verify the actual selected version and [primary sources](official-sources.md).
