# CI and environment limitations

Determine runner OS, privileges, network namespace support, available tools and allowed endpoints. Prefer unprivileged synthetic tests when possible; separate privileged integration jobs and require explicit authorization. Use unique ports/resources, bounded setup/readiness/timeouts, reproducible configs and teardown in failure paths. Missing capability means NOT VERIFIED for required real checks, not success via skipped test or unauthorized privilege escalation. Do not install tools/change runner or production network automatically.

Verify the actual selected version and [primary sources](official-sources.md).
