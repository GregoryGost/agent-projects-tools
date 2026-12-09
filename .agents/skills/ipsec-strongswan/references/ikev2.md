# IKEv2 exchanges and authentication state

IKE_SA_INIT negotiates algorithms, DH/nonces; IKE_AUTH authenticates identity and normally negotiates initial CHILD SA (exceptions such as childless initiation). CREATE_CHILD_SA handles new or rekeyed SAs; INFORMATIONAL handles control/delete/liveness. Separate exchange progress, authenticated IKE SA, installed CHILD SA and observed protected traffic. Handle retransmissions, failure notifications, simultaneous negotiation/rekey and stale callback generation through actual engine, not a second hand-written FSM.

Verify the actual selected version and [primary sources](official-sources.md).
