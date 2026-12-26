# Task execution and shutdown

Check executor auto-configuration, custom beans, qualifiers, applicationTaskExecutor and async configuration. With supported Java and `spring.threads.virtual.enabled=true`, Boot's auto-configured virtual task executor uses `SimpleAsyncTaskExecutor`. Pool size and queue properties do not bound it.

Check `spring.task.execution.simple.concurrency-limit` and `spring.task.execution.simple.reject-tasks-when-limit-reached` against the selected patch. A positive limit can block the submitter unless rejection is enabled. Keep event loops free of blocking admission. Bound inbound demand separately.

Virtual threads are daemon threads. For worker-only applications verify process lifetime and `spring.main.keep-alive` where applicable. Test readiness withdrawal, intake shutdown, in-flight drain and termination against the deployment grace period.
