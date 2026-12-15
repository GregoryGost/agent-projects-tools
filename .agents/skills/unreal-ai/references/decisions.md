# Behavior Tree and StateTree decisions

For a Behavior Tree trace AIController possession, Blackboard key type and writer, decorators and abort modes before changing task code. Observe which event triggers reevaluation. A service interval affects freshness. Check whether a node is shared or instanced and keep transient data per execution. An aborted latent task must unregister listeners and complete the abort through the supported path.

For StateTree inspect schema, bound context, active parent and leaf states, running tasks and transition priority. UE 5.9 exposes completion status and whether a task contributes to state completion. A forced transition can bypass entry conditions. Global evaluators and tasks can keep data across root-to-root transitions. Test re-entry and stale state explicitly.

Record the last valid input, decision reason and selected action at the transition. A trace of state changes is often more useful than logging every tick.
