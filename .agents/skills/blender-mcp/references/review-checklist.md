# Blender MCP Review Checklist

- [ ] Official Blender Lab implementation was identified.
- [ ] MCP/add-on version or pinned source is known.
- [ ] For live work the intended process, file and scene are unambiguous. For background jobs the binary, input revision and possible synchronization writes are known.
- [ ] The actual target patch matches project constraints. Bundled documentation matches the relevant Blender version or was excluded from version-sensitive decisions.
- [ ] The execution policy permits every code call, including inspection.
- [ ] Current tool catalog was used for the active version.
- [ ] Dedicated summaries/docs/screenshots were preferred for inspection.
- [ ] `execute_blender_code` is bounded and returns structured evidence.
- [ ] Real side effects were classified independently of MCP annotations.
- [ ] Weak sandbox was not treated as a security boundary.
- [ ] Unrelated files/secrets/network/environment were not accessed.
- [ ] Incidental UI state was preserved/restored where practical.
- [ ] Live Editor was not silently replaced by background Blender.
- [ ] MCP/add-on/client configuration was not changed without authorization.
