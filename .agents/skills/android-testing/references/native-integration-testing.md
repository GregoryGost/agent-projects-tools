# Native integration testing

- With active native materials, test actual Kotlin/JNI/native consumer, generated ABI contracts and loaded SOs on required API/ABI/page-size matrix. Host unit tests and cross-build cannot prove ART callbacks or Android loader behavior.

- Cover load/registration, boundary conversions, exception/error, native thread attach/detach, cancellation and resource ownership under repeated start/stop. Check CheckJNI/sanitizers only on supported authorized configurations.

- Verify ELF, packaging and runtime evidence independently; test transitive native dependencies and release shrinker effects where relevant. Preserve logs and matching symbols.

- Report runtime checks per actual artifact/ABI/device, and distinguish leak observation from proof of leak freedom.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/guide/practices/page-sizes
- https://developer.android.com/ndk/guides/memory-debug
