# libcharon threading and lifecycle

Inspect selected daemon.h, init/start/destroy call sites, settings/plugin setup, job processor, IKE SA manager checkout/checkin and bus listener contracts. Charon's manager serializes ownership of a given IKE SA; retaining a checked-in pointer or mutating from callback without contract is unsafe. Do not hold application locks across blocking bus/job callbacks. On teardown stop producers and reject old generations, unregister listeners per API, terminate/drain jobs and SAs, then release dependent objects/library in verified order. Document partial initialization rollback and exact version ABI.

Verify the actual selected version and [primary sources](official-sources.md).
