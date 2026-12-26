# Consumer group progress

Use a poll-thread completion queue for offloaded work. Disable conflicting auto-commit behavior for manual completion tracking. Pause partitions before capacity is lost, keep polling as required, then resume after bounded recovery. Account for fetched bytes as well as `max.poll.records`.

Track delivered positions and the earliest outstanding record, including noncontiguous offsets. Commit the next safe position rather than the largest completed offset. Handle commit failures, revocation versus lost ownership and stale assignment epochs. Use `wakeup` for supported cross-thread shutdown and close on the owner thread.
