# Dependency decision order

Start with the approved project contract, its version constraints and existing abstractions. For a new need, compare the supported JDK facility, enabled framework facilities, vendor SDK and focused maintained libraries in that order. Reuse an approved implementation when it fits. A bespoke implementation needs a concrete unsatisfied requirement. Evaluate security maintenance, license, binary footprint, transitive conflicts, thread model and tests before changing the graph.

For utilities, identify the specific missing operation before adding Guava or Apache Commons. Measure memory and boxing before fastutil primitive collections. Verify the default return value versus absence. Keep implementation types out of public APIs unless intentional. Treat MVEL expressions as executable code restricted to trusted authors.
