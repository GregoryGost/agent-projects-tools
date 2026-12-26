# Container and proxy boundaries

Prefer constructor injection for required collaborators. Confirm component scanning, qualifiers, conditional definitions and actual singleton thread safety. Make initialization and destruction ownership explicit. Avoid network calls during construction unless part of the startup contract.

In proxy mode self-invocation bypasses advice. Check JDK interface versus class-based proxies, method visibility, final methods and infrastructure activation. Move a real responsibility to a managed collaborator or use an explicit programmatic boundary where appropriate. Verify retry, security, cache and transaction advisor order with an integration test.
