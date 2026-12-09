# Build, ABI and licensing

Record target C toolchain, architecture, strongSwan release, selected plugins and actual linked dependencies. Verify symbol visibility and initialization ordering; do not assume header/API parity across tags. Review upstream LICENSE/COPYING and each linked component's license; strongSwan GPL and commercial licensing availability are component/arrangement dependent, not a blanket right to distribute proprietary embedding. Escalate unresolved distribution terms. Test actual target ABI and runtime plugin availability; a successful link is insufficient.

Verify the actual selected version and [primary sources](official-sources.md).
