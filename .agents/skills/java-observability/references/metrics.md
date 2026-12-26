# Micrometer, Actuator and Prometheus

Use the existing ObservationRegistry or MeterRegistry conventions. Avoid duplicating automatic HTTP instrumentation. Record latency with units and meaningful histogram buckets. Track queue age, active work, rejections, retries, redelivery and pool usage where relevant. Check cardinality as the product of tag values and buckets.

For Prometheus verify the registry, actual management path, exposure, authorization, network reachability and scraped data. Liveness should avoid shared dependency checks that can trigger restart cascades. Include external systems in readiness only when their failure truly prevents serving. Check probes on the serving path where required.
