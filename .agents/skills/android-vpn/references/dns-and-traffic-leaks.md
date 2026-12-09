# DNS, IPv6 and traffic leaks

- Define desired DNS servers, search domains, endpoint resolution path, split DNS needs, IPv4/IPv6 routes, private DNS/DoH behavior and fail-open/closed policy. Builder.addDnsServer and search domains do not create a universal per-domain DNS routing guarantee or control arbitrary app resolvers.

- Builder defaults block a family if no address/route/DNS for it was added; adding one allows that family, and allowFamily can enable fall-through. Explicitly analyze permitted destinations and family policy. Do not enable bypass or omit IPv6 merely to pass an IPv4 test.

- Check transport protected/bound DNS separately from tunneled client DNS; consider reconnect, interface replacement, other apps, private DNS, caching and lockdown. Do not call UI 'kill switch' unless demonstrated under applicable platform enforcement.

- Use authorized controlled IPv4/IPv6/DNS endpoints and packet/connection evidence during connected, startup, failure, handover and stop states; redact payloads and identifiers.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/Network
