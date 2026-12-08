# Generator expressions

- Generator expressions evaluate in a generation or build-related context, not as ordinary configure-time if() conditions. Verify supported expression/context and minimum version; use file(GENERATE) or an approved diagnostic target when appropriate rather than message() to evaluate them.
- Use CONFIG, PLATFORM_ID, COMPILE_LANGUAGE, COMPILE_LANG_AND_ID and appropriate link-language/compiler expressions for proven conditional requirements. Quote expressions containing semicolons/spaces so the parser passes them intact; use list-aware expressions only when supported.
- Distinguish BUILD_INTERFACE and INSTALL_INTERFACE, consumer versus producer context, and target-property evaluation. Do not embed build-host paths into installed usage requirements.
- Visual Studio/Xcode cannot represent all per-language target-wide definitions/includes/options separately; check version-specific restrictions and effective compile lines; separate targets only when a real limitation requires it.
- Do not assume a configuration exists, force a Debug/Release naming scheme or use configure-time CMAKE_BUILD_TYPE to decide multi-config target properties.
Source: [generator expressions](https://cmake.org/cmake/help/latest/manual/cmake-generator-expressions.7.html).
