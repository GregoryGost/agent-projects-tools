# DNS policy and leak scenarios

Use controlled resolver responses for NXDOMAIN/NODATA/SERVFAIL, TC with TCP retry, timeout, TLS identity failure, TTL expiry and split views. Test bootstrap cold start and circular dependency, network/profile switch, v4/v6 and app/system resolver coverage. Observe relevant physical and tunnel egress including configured encrypted DNS endpoints; DNS port 53 capture alone cannot prove no encrypted bypass. No sensitive query history or real resolver mutation without authorization.

Verify the actual selected version and [primary sources](official-sources.md).
