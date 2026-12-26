# Troubleshooting

For unsupported class versions inspect the exact failing entry and selected engine. For missing references check dependency closure, optional integrations and JDK modules. Use narrow warning exclusions only for proven unreachable optional paths with tests. Avoid global `-dontwarn` and `-ignorewarnings`.

For a release-only failure hold inputs constant and vary one transformation phase at a time. Inspect the final classpath and names before widening a keep rule. Remove diagnostic switches and rerun the complete release.
