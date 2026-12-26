# Boot 4.1 dependency boundaries

Resolve the exact `spring-boot-dependencies` BOM and Framework 7 patch. Check the release's Java, servlet container and build requirements. Keep managed versions unless a documented override is required and tested. A BOM supplies constraints, not starters.

Boot 4 modularized features and tests. Select the smallest appropriate published starter or module, check package moves and transitive clients, then inspect the condition report. Avoid importing both server stacks solely to obtain a client. Verify the actual web application type.
