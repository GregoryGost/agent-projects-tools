# Spring Boot executable archives

Prefer processing the application classes before the owning Boot packaging step. Verify `BOOT-INF/classes`, nested `BOOT-INF/lib` storage, loader classes, `Main-Class`, `Start-Class`, indexes and layers in the final archive. Exclude duplicate original classes and sign only the final form.

Test component scans, generated bean names, configuration properties, proxies, validation, controllers and `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports`. Check any `spring.factories` registrations and shared resources separately. Launch the packaged JAR outside the build classpath.
