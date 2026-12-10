# Kotlin coroutines rules

Activate only via exact kotlin_coroutines.md Active Rules entry, kotlin-coroutines Active Stack Profiles entry, or enabled Kotlin Coroutines Profile naming the exact pair. Verify the actual kotlinx.coroutines runtime and selected target.

## Required skills

- kotlin-coroutines
- kotlin-core

Required rule: .agents/rules/kotlin_core.md (must be independently active).

## Engineering constraints

- Preserve structured parent/child lifetimes. Identify scope and Job owners, result and exception consumers, cancellation and shutdown contract; no accidental parent replacement, detached work or default GlobalScope. Supervision requires deliberate independent failure semantics and error observation.
- Use actual blocking/interruptibility evidence and platform-supported dispatchers. suspend does not imply nonblocking; no routine runBlocking within suspending/UI work. Limit parallel/in-flight work and queues according to verified needs.
- Preserve external cancellation; do not treat CancellationException as ordinary failure or retry. Verify timeout boundaries, acquisition/return races and essential bounded suspend cleanup. Cancellation request alone is not completion.
- Protect shared invariants with appropriate synchronization; ensure resources, callbacks, permits, channels and owned jobs are released on required exit paths. Do not cancel/close borrowed scopes or shared dispatchers/resources.
- No implicit dependencies, Android lifecycle scopes, Flow overlay, tool changes or new concurrency architecture. Verify supported APIs/opt-ins and authorized project checks; report missing gates as NOT VERIFIED.
- Follow focused kotlin-coroutines references and independently active testing/Flow overlays; respect request routing and architecture/ownership gates.
