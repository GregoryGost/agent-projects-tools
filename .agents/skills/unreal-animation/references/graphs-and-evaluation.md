# Pose selection and evaluation

Trace the current state machine transition, Blend Space inputs, cached poses, masks, slots, montages and additive base through the final AnimGraph output. Check update order before adjusting a blend curve. An Animation Blueprint Event Graph runs on the game thread. Use supported thread-safe update paths and Property Access where appropriate. Guard owner changes and avoid reading arbitrary game state from worker code.

## Motion Matching selects the wrong clip

Check the active Pose Search database and schema, skeleton, trajectory units, sampled history, filters, costs and transition constraints. Inspect the candidate ranking at the failing frame with available debugging tools. Compare repeated starts, stops and turns. A missing candidate needs a different correction from an incorrect cost.

UE 5.9 introduces an experimental UAF runtime and Anim Tree tools. Verify runtime-specific node contracts and debug data before transferring assumptions from traditional Animation Blueprints. Never convert assets merely to use an example.
