# Inputs and version support

Inventory `-injars`, `-outjars` and `-libraryjars`. Program classes are transformed and written. Library classes resolve references and need separate runtime provision. Include relevant target JDK modules from the correct JDK and account for duplicate module descriptors, multi-release entries and nested libraries.

ProGuard 7.4 added Java 21 support and 7.8 added Java 25 support. Check the resolved engine, class-file versions of all inputs and later fixes. Bytecode reader support alone establishes neither Gradle plugin compatibility nor Java 21 execution of 25 code.
