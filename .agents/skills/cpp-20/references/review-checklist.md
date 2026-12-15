# C++20 review checklist

Use only the rows relevant to the change. Read the actual declarations, definitions, callers, build settings and tests before classifying a finding.

| Challenge | Evidence that resolves it |
| --- | --- |
| Did the change raise a supported minimum? | Compare promised and effective dialects for affected targets and header consumers, including the oldest supported consumer. |
| Could a newer toolchain hide missing support? | Check the selected library, feature revision, applied fixes and actual operations. Separate compile, link and runtime results. |
| Can both sides parse and agree on the same interface? | Instantiate shared templates. Check overloads, UTF-8 types, conditional inline definitions, layout and ABI. |
| Is the concept too broad or too narrow? | Exercise an intended type, a near miss and an overlapping overload. Verify the selected operation. |
| Can a view, iterator or span survive its owner? | Identify backing storage, callable captures, invalidation and the last use after return or suspension. |
| Can stop race with a queued resume or callback? | Trace stop before registration, during wait and at completion. Identify who joins, drains and destroys. |
| Can a wait miss a transition? | Establish publication, memory order, value changes, notification and shutdown. |
| Does the comparison match the domain? | Check equivalent keys, unordered values, reversed operands and any hash relation. |
| Does the importer see the intended API? | Compile a consumer, instantiate exported entities and check dependencies after a rebuild. |
| Is a performance claim reproducible? | Compare equivalent work and configurations with the project's measurements. |

## Three cases for a profile review

1. **Only C++17.** With C++ Core active and no C++20 Profile, the base remains usable. A compiler that defaults to a newer mode cannot activate this pair.
2. **C++20 implementation and C++17 public header.** An internal span is eligible with verified support. A new unconditional span parameter in that header is a compatibility regression. Verify the actual C++17 caller as well as the implementation.
3. **Incomplete selection.** A `cpp-20` entry without the versioned section, an inactive base rule, or a missing dependency validator prevents use of the dependent profile. Report the exact gap. Do not rewrite the project profile automatically.

Report findings with the affected configuration, path, evidence, consequence and narrowest correction. Distinguish an observed failure from a missing check or an optional improvement. Record the final snapshot and any mandatory check that remains NOT VERIFIED.
