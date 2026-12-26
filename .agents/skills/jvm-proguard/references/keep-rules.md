# Keep rule semantics

`-keep` preserves matched roots and specified members subject to modifiers. `-keepclassmembers` protects specified members only if the class survives. `-keepnames` permits removal. A name rule cannot rescue a class found only by reflection.

For a provider instantiated solely by a descriptor, a fixture rule such as `-keep class example.FileProvider { public <init>(); }` preserves that class and constructor. Verify the actual descriptor and constructor. Inspect seeds and behavior before adding `allowoptimization`, `allowshrinking` or `allowobfuscation`. Avoid package-wide blanket keeps.
