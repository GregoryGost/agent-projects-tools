# Render passes and first-use stalls

For custom HLSL or a render extension, trace data from the game thread to an immutable snapshot, render commands and RHI resources. Never rely on a queued callback retaining a live mutable UObject. Check parameter layout, buffer sizes, texture formats, access mode, dispatch bounds and behavior at odd resolutions or multiple views.

For RDG, declare every consumed and produced resource in the pass contract. Check which downstream output keeps the pass live, whether reads precede writes and whether external registration or extraction is needed across graph boundaries. Avoid retaining transient graph references across frames or forcing global synchronization to conceal a lifetime bug.

For a first-use hitch collect the frame trace alongside asset loads, shader jobs and pipeline creation. Compare cold and warm runs with identical settings. Verify existing PSO precaching or bundled cache coverage against the actual platform and draw path before broadening permutations.
