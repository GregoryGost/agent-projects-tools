# Game Audio in practice

## One machine, two cameras

A running machine should remain continuous when switching from an external camera to an interior view. Trace the same emitter identity, the active listener, perspective mix and loop position across the switch. Determine whether both layers are intentionally crossfading or a second persistent instance began.

For a load-dependent layer, compare two runs at equal shaft speed and different applied load. Then vary speed at constant load. If both changes affect the same control unintentionally, check source mapping before adjusting the mix. Inspect the shutdown transition after abrupt despawn.

## When important cues disappear

1. Confirm the source event, timestamp and recipient. Repeated network delivery can trigger duplicate one-shots.
2. Check allocation and replacement rules at the busiest point. Verify which voices continue, restart or lose their playback position after becoming audible again.
3. Hold the source still and rotate the listener. Compare spatial placement with camera orientation and occlusion. Inspect the output route before diagnosing a missing source.
4. Verify the alternate indicator when muted. A routing trace can establish event delivery but cannot establish intelligibility on a target device.

## Further reading

- [Epic sound concurrency reference](https://dev.epicgames.com/documentation/unreal-engine/sound-concurrency-reference-guide?lang=en-US) illustrates engine-specific limits and resolution policies. Verify the selected runtime separately.
