# Packet-flow diagrams and scenario traces

Illustrative, not mandatory ordering or enum. Each exit consumes/releases original ownership or transfers it under a defined contract.

### L3 forwarding
```mermaid
flowchart TD
 I[Ingress IP] --> V{Valid and allowed?}
 V -->|no| D[Drop or permitted reject]
 V -->|yes| L{Local destination?}
 L -->|yes| S[Local delivery]
 L -->|no| R{Route and next hop valid?}
 R -->|no| E[Drop or permitted ICMP error]
 R -->|yes| F[Router hop and egress policy]
 F --> O[Forward or drop]
```
A local response or ICMP error is new local-origin traffic, not an unconditional egress bypass.

### Userspace split tunnel and return
```mermaid
flowchart TD
 T[TUN ingress] --> P[Validate and session policy]
 P --> Q{Flow and route action}
 Q -->|VPN| W[Engine selector and encapsulation]
 Q -->|DIRECT| R[Authorized relay or direct path]
 Q -->|LOCAL| L[Authorized local service]
 Q -->|DROP| D[Release packet]
 W --> E[Outer transport egress gate]
 R --> E2[Direct egress gate]
 E --> N[Underlying network]
 E2 --> N
```
```mermaid
flowchart TD
 A[Outer packet] --> B{Authenticated and decapsulated?}
 C[Relay response] --> F{Associated flow valid?}
 B -->|yes| G[Inner session and ingress gate]
 F -->|yes| G
 B -->|no| D[Drop and release]
 F -->|no| D
 G --> H{Delivery allowed?}
 H -->|local| L[Local service]
 H -->|TUN| T[Deliver inner or synthesized packet]
 H -->|no| D
```
Relay-generated packets are not necessarily original IP packets.

### Local and control classes
```mermaid
flowchart TD
 A[Local origin] --> B{Authorized traffic class}
 B -->|outer VPN| C[Underlying transport policy]
 B -->|in-tunnel BGP| D[Independent permitted tunnel bootstrap]
 B -->|DNS upstream| E[Resolver and transport policy]
 B -->|unclassified| F[Declared deny or unresolved]
 C --> G[Verify endpoint and egress]
 D --> G
 E --> G
 G --> H[Send or drop]
```
### Control and forwarding
```mermaid
flowchart TD
 U[UPDATE or WITHDRAW] --> I[Import validation and policy]
 I --> R[RIB and best path]
 R --> F[Build effective FIB and policy]
 F --> P[Publish coherent generation]
 P --> L[Packet lookup]
 L --> E[Current authorized egress]
```
### Restrictive change, ownership and fast path
```mermaid
flowchart TD
 O[Old DIRECT decision] --> R{Current policy permits?}
 R -->|no| I[Invalidate and terminate or revalidate]
 I --> Q{Queued packet still eligible?}
 Q -->|no| D[Discard and release: terminal]
 Q -->|reclassify| N[New decision under current policy]
 R -->|yes| E[Final synchronized egress gate]
 N --> E
 E -->|permitted| S[Send and transfer or release]
 E -->|denied| D
```
```mermaid
flowchart TD
 P[Owned buffer] --> Q{Queue accepts?}
 Q -->|no| F[Producer releases]
 Q -->|yes| C[Consumer owns]
 C --> X{Downstream accepts ownership?}
 X -->|yes| S[Transfer: downstream owns]
 X -->|no or cancelled| D[Consumer releases: terminal]
```
```mermaid
flowchart TD
 I[Packet] --> C{Cache and generation valid?}
 C -->|no| R[Reference path and policy]
 C -->|yes| G[Mandatory egress gate]
 R --> G
 G --> E[Authorized send or drop]
```
Bad: direct cached send after tighter policy, or release both producer and consumer after transfer. Good: prove eligibility at enforcement boundary and exactly one release path per ownership contract.

Use the actual project contract and version-matched [primary sources](official-sources.md).
