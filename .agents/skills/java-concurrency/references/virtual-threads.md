# Virtual threads and resource limits

Use a virtual thread per blocking task where supported. Limit costly operations by resource. A semaphore acquired inside millions of submitted tasks still retains millions of waiters. Use bounded ingress or immediate admission before submission. Couple any waiting allowance to the caller deadline.

On 21 a blocking call while holding a monitor can pin a carrier. JDK 24 substantially removed monitor-related pinning. Investigate remaining native or foreign calls and lock contention using version-appropriate JFR events. Avoid pooling virtual threads or storing expensive per-thread caches.
