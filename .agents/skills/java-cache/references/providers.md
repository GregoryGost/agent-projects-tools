# Provider selection and capacity

With Boot 4.1 check explicit CacheManager, CacheResolver and `spring.cache.type` before auto-detection. Eligible Redis precedes Caffeine in Boot's provider ordering. Check proxy self-invocation and which key and manager each annotation actually uses. A synchronized load does not imply cluster-wide single flight.

For Caffeine choose size or weight, expiry and a bounded loader executor. Refresh may continue serving an older value. Exercise failures, eviction and expiration with a controllable ticker. Bound negative entries and use jitter when coordinated expiry can overload the origin.
