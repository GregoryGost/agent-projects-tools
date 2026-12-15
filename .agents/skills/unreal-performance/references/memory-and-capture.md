# Residency, traces and tool ownership

For increasing memory, compare stable points before loading, at peak, after unload and after repeated cycles under the same collection policy. Check Memory Insights allocation lifetimes and call stacks where supported. Trace owners of live UObjects, streaming handles, texture mips and pooled resources. An allocator retaining capacity is different from continuously growing live allocations.

Use Asset Loading Insights to relate stalls to package dependencies, Networking Insights for packet and object costs and CPU or GPU tracks for the cost of processing them. Record unavailable channels and missing symbols. Some memory evidence requires tracing from startup.

UE 5.9 offers experimental Editor PerfToolset operations via Unreal MCP and a separate Unreal Insights MCP server for capture and analysis. Verify endpoint, client process, session ID, active trace owner and available schemas before issuing commands. Prefer an existing relevant trace when sufficient. Never interrupt another recording. Limit duration and storage, confirm completion and retain or remove only artifacts covered by the project policy.
