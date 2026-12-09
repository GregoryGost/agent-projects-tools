# Logcat, ANR and crash diagnosis

- Use authorized device and targeted package/PID/tag/time/buffer selection; PID may change after restart, so capture relevant lifecycle and process IDs. Do not clear shared logs or collect indiscriminate personal data.

- Preserve original crash/ANR stack and timestamps; distinguish Java exception, native signal/tombstone, ANR, OS kill and instrumentation failure. Symbolicate/retrace against exact build artifacts.

- Correlate state, thread, operation and device/variant with failing scenario; avoid conclusions from one warning without causal evidence.

- Stop owned logcat subprocess on completion, redact secrets and report unavailable privileged tombstones or traces.

## Primary sources

- https://developer.android.com/tools/logcat
- https://developer.android.com/topic/performance/vitals/anr
- https://developer.android.com/ndk/guides/ndk-stack
