# Device, peer and lifecycle

Inspect NewDevice, Up/Down/Close and selected adapter ownership, actual failure semantics and concurrent calls. A running device is not proof of a peer handshake; a recent handshake is not proof of current bidirectional connectivity. Serialize desired/observed state and reject old callbacks on profile switch; verify which owner closes TUN and Bind before closing externally. Stop work, wake readers, drain queues, wait for workers and release keys/handles according to actual source.

Verify the actual selected version and [primary sources](official-sources.md).
