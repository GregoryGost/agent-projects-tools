# Service providers and modules

Trace the calling class loader and context loader. Preserve `META-INF/services` on the classpath and `uses` / `provides` in named modules. Keep provider creation supported in the chosen deployment. Test zero, multiple and invalid providers without relying on incidental discovery order.

Distinguish exported types from packages opened for deep reflection. Scope opens to actual readers. Inspect automatic module names, duplicate packages and shaded resources in the distributable.
