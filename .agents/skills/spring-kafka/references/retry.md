# Blocking and nonblocking recovery

Choose a supported DefaultErrorHandler and recoverer for the nontransactional case, or the configured rollback path such as DefaultAfterRollbackProcessor under transactions. Verify that errors intended to roll back actually escape the handler. Check result handling and timeout of dead-letter publication.

Retry topics move work past the original record and can lose ordering. Spring Kafka 4.1 nonblocking retries do not support batch listeners or container transactions. Check topic provisioning, retention, partition counts, ACLs, delivery headers and the terminal DLT policy. Avoid multiplying broker retries by method retries.
