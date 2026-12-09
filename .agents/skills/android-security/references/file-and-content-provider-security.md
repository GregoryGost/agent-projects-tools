# File and ContentProvider security

- Choose app-private or scoped storage and SAF user-granted URI access according to requirements; avoid broad external storage or shared file paths for secrets. Treat filenames, content URIs and stream metadata as untrusted.

- Use FileProvider with narrow configured roots and scoped read/write grants; don't expose root or broad directories, arbitrary paths or world-readable files. Validate authority and access, revoke transient grants where contract requires.

- Validate traversal/symlinks and file size/type before operations; use safe canonical path/atomic writes where appropriate, avoid TOCTOU assumptions and untrusted archive extraction. Check provider caller permissions and projection/query inputs.

- Test unauthorized caller, malformed URI/path, revoked grant, oversized input and actual release provider configuration.

## Primary sources

- https://developer.android.com/training/data-storage
- https://developer.android.com/training/secure-file-sharing/setup-sharing
- https://developer.android.com/privacy-and-security/risks/file-providers
- https://developer.android.com/privacy-and-security/risks/path-traversal
