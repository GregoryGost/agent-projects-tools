# Core, JetStream and publication

Core NATS provides at-most-once delivery to current subscribers. A queue group is not a persistent backlog. For JetStream verify stream subject capture, retention mode, maximum age, discard limits and storage. Confirm JetStream publish acknowledgements and asynchronous failure handling.

Use a stable `Nats-Msg-Id` for appropriate duplicate suppression within the configured window. A lost publish acknowledgement or replay after the window can still cause duplicates. Keep business idempotency. For KV operations check revision-based updates, history and delete markers when used.
