# WebView security

- Use WebView only when selected; restrict loaded origins/schemes and navigation, avoid arbitrary untrusted content with privileged JavaScript interfaces. Disable unnecessary JavaScript, file/content access and mixed content; verify target-dependent defaults.

- Validate every bridge operation and origin model; addJavascriptInterface may expose objects to frames without reliable origin authentication. Prefer supported narrow message APIs with origin restrictions where suitable. Do not ignore SSL errors.

- Do not load secrets in URLs or expose private files via file://; use WebViewAssetLoader or supported local content mechanisms where appropriate. Handle downloads, external intents and safe browsing deliberately.

- Test untrusted URL/redirect/frame, bridge misuse, file access and TLS failure in actual release-like WebView; no arbitrary browsing of user data.

## Primary sources

- https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges
- https://developer.android.com/privacy-and-security/risks/webview-unsafe-file-inclusion
- https://developer.android.com/develop/ui/views/layout/webapps
