# Project identity and object lifetime

Resolve `EngineAssociation` against the installation or source registration. For an in-tree project or plugin without that field, follow the host build and CI selection. Check `Engine/Build/Build.version`, executable or log version and source revision where applicable. A zero changelist alone cannot identify a fork. Resolve effective plugin and platform overrides before attributing behavior to `DefaultEngine.ini`.

## Choose a lifetime

Keep class defaults and default subobjects in construction. Distinguish load and `PostLoad` from spawning and construction scripts. Construction can repeat in the Editor. Use component registration for registration-bound resources and pair it with unregistration. Bind gameplay work when the world and dependencies are ready. Avoid relying on ordering between unrelated actors.

`EndPlay` covers level removal and travel as well as destruction. An actor can return after a streamed level reload before GC. Release gameplay subscriptions and cancel owned work there, make re-entry safe and reserve final destruction for remaining resource cleanup. For a late result, check the weak owner, request generation and world before applying on the permitted thread. Reproduce by unloading during a pending load and returning to the same map.
