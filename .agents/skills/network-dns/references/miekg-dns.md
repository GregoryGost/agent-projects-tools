# miekg/dns client and server contracts

Check selected module/version, Msg pack/unpack, Client.Net, Dialer, TLSConfig, Exchange/ExchangeContext and Server/ResponseWriter lifecycle. Client.Exchange performs no automatic retries or TCP fallback on TC per upstream docs; caller implements bounded policy. Check exact context/timeout and reply validation semantics; do not assume all checks are automatic. Set EDNS via supported API, handle return errors vs DNS RCODE. Avoid shared mutable Msg during concurrency; close owned connections and servers per selected contract.

Verify the actual selected version and [primary sources](official-sources.md).
