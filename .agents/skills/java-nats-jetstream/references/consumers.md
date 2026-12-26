# Pull, acknowledgements and redelivery

Match durable name, delivery start, filters and explicit acknowledgement policy. Size pull count, bytes, expiry, outstanding requests and `MaxAckPending` across subscribers. Account for client buffers and queued processing. Do not fetch a batch that can expire while waiting locally.

For explicit acknowledgements size `AckWait` against processing and queuing. Configured `BackOff` overrides the acknowledgement timeout schedule. A plain NAK can cause immediate redelivery. Use a supported delayed NAK when intended. Bound progress acknowledgements and handle late ACKs and overlapping deliveries safely.
