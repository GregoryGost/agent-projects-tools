# Contexts and workers

Check standard, worker and virtual thread deployment modes against the selected Vert.x version. A logical context can outlive a thread. Use the supported context handoff for callbacks originating outside Vert.x. Do not wait synchronously for progress on the same event loop.

Check the ordered behavior of `executeBlocking` for calls from one context. Use dedicated bounded resources for long work. Handle failure in composed futures and stop periodic tasks during undeployment. The owner closes shared infrastructure after dependents.
