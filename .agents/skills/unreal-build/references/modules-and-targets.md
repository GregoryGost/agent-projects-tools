# Module boundaries and target diagnostics

Start with the exact `.Target.cs` target type (Editor, Game, Client, Server or Program), platform and supported configuration (for example Development, Test or Shipping). Availability varies by distribution. Read `.uproject` and `.uplugin` enablement, then the module's `.Build.cs`. A plugin dependency and a linker dependency answer different questions. UE modules are distinct from C++20 language modules.

If a public header includes another module's type by value, check whether public consumers need that dependency. Prefer a legal forward declaration and private include when sufficient. Check exported symbols and the module API macro at dynamic boundaries. Consider startup and shutdown order for registered delegates and dynamically loaded modules.

## Editor succeeds, Game fails

Inspect the first inclusion or link chain leading to an Editor module. Move authoring code into its Editor boundary. Distinguish compilation of editor code from inclusion of editor-only data in serialization. Confirm UHT and consumer builds under relevant defines. An approved non-unity or reduced-PCH build can expose missing direct includes without changing global project defaults.
