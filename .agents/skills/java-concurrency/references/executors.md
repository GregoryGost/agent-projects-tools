# Platform workers and overload

`newFixedThreadPool` has an unbounded queue. With `ThreadPoolExecutor`, tasks queue after core capacity, so an unbounded queue can defeat the intended maximum. Choose finite capacity, explicit rejection and an observable terminal result for every submission.

`CallerRunsPolicy` runs on the submitter under saturation and discards after shutdown. It can block event loops or strand futures. Prefer an explicit refusal path where callers must know the outcome. Size by time budget as well as item count. Bound payload bytes separately.
