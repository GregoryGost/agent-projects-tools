# Packet analysis and fixtures

Use Wireshark/tshark or selected parser offline where suitable; distinguish captured vs wire length, retransmission heuristics, packet direction, tuple/encapsulation and missing data. Build synthetic fixtures with valid and invalid lengths, checksums when relevant, extension chains, fragments, duplicate/reordered input and clear expected decode/drop. Do not copy production credentials or payloads into fixtures. Record sample origin and tool version; verify actual parser assertions instead of visual inspection alone.

Verify the actual selected version and [primary sources](official-sources.md).
