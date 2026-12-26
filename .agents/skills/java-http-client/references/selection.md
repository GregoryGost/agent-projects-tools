# Choosing and verifying a client

Reuse an existing configured client when it satisfies the contract. Consider JDK HttpClient for ordinary JDK use, RestClient for a synchronous Spring caller, WebClient for reactive streams and OkHttp where approved features or interoperability justify it. Use Boot-provided builders where applicable to retain customizers, SSL and observation.

With Boot 4.1 defaults inspect the first available synchronous transport in order of Apache HttpComponents, Jetty, Reactor Netty, JDK HttpClient and HttpURLConnection. For WebClient check Reactor Netty, Jetty, Apache and JDK in that order. Explicit factories, connectors and configuration can override discovery. Check the actual client after a dependency change.
