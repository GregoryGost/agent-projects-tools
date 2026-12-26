# Reference counts

A derived `slice` or `duplicate` can share the original lifetime. Use a retained view or copy for independent asynchronous ownership. For `SimpleChannelInboundHandler` check automatic release. If forwarding a reference that would be automatically released, transfer an appropriate retained reference.

Consumers release what they own. Forwarding through the pipeline normally transfers responsibility. Track failed submission before transfer, exceptions and cancellation independently. Use supported leak detection in controlled tests and clear queued test messages.
