# Context selection

Select `@WebMvcTest`, `@WebFluxTest` or `@DataJpaTest` for the matching slice. Inspect included auto-configurations and security. Use Spring Framework's `@MockitoBean` for context overrides in Boot 4 and regular Mockito for plain units. Confirm the override replaces the intended bean. Avoid replacing the behavior under test.

Use `@SpringBootTest` with `RANDOM_PORT` for an actual server. The server handles the request outside a test-thread transaction. Verify committed effects with an independent reader and explicit cleanup. Mock transports leave socket handling untested.
