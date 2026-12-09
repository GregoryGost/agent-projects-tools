# strongSwan components and plugin selection

libstrongswan provides shared infrastructure; libcharon implements IKE daemon machinery; libipsec handles userspace IPsec. Inspect actual build options, plugin registrations, crypto providers, kernel/socket backends, credentials and settings. VICI/swanctl and daemon embedding are different control boundaries. Avoid copying daemon lifecycle blindly or using internal structures as stable ABI. Verify plugin capability at runtime and handle init failure without partial configuration being marked ready.

Verify the actual selected version and [primary sources](official-sources.md).
