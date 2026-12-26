# Jupiter, assertions and generated fixtures

JUnit 6 needs a Java 17+ test runtime. Align Jupiter, Platform, engine and launcher via the selected BOM. Check discovery filters, tags, parameterized cases and test counts. Use AssertJ assertions that express the actual invariant. Avoid recursive comparisons that silently ignore contract fields.

Prefer explicit minimal fixtures. With Instancio fix fields that determine the branch and record the failing seed, model and library version. Retain a minimal deterministic regression. For Mockito use strict stubs at collaborator boundaries. Verify the resolved mock maker and permitted explicit test JVM agent for inline mocking on 21+, including interactions with coverage instrumentation.
