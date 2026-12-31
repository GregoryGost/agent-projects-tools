# Game Visual Effects in practice

## A dust trail crossing a surface boundary

Start on a dry patch, cross a wet strip, lose contact and land. Trace contact time, material classification, relative motion and emitter state. Existing dust may dissipate while new emission stops. Separate lifetime policy from stale contact. A trail in midair can result from either.

Mark the spawn location in the expected space. Move and rotate the emitter rapidly. Previously deposited particles should follow the intended frame. Teleport and reuse the emitter to expose a streak from a previous owner. Compare rest, maximum travel and an off-screen return before changing bounds.

## Quality and cost

Compare one close plume with several distant overlapping plumes. Record active instances, screen coverage, update cost and frame timing. Reduce projected size while holding particle count fixed, then vary active count at similar coverage. This separates plausible fill cost from per-instance work. Confirm with target traces.

For a warning effect repeat at minimum quality and with reduced motion. Verify a stable alternate signal. Review the composed frame sequence, including overlapping flashes and transitions, under applicable guidance.

## Further reading

- [Epic Niagara scalability guidance](https://dev.epicgames.com/documentation/unreal-engine/scalability-and-best-practices-for-niagara?lang=en-US) illustrates instance budgets and culling.
- [Xbox Accessibility Guideline 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) covers flashing content.
