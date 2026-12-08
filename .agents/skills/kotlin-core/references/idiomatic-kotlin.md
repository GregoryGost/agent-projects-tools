# Idioms and style

Read local .editorconfig, project formatter and nearby owned code first. Use Kotlin conventions for unspecified style: four-space indentation, descriptive camelCase identifiers, PascalCase types, related declarations grouped; keep overloads together. Use uppercase underscore constants where the documented constant convention applies. Avoid wildcard imports or automatic rearrangement when the selected formatter says otherwise; preserve public names, serialization/reflection contracts and generated sources.

Use val for non-reassigned bindings, named/default arguments when they clarify call sites, expressions when readable, top-level helpers when there is no object responsibility. Prefer simple loops over nested chains when early exits, side effects or error paths become obscure. For scope functions choose by receiver/result: let/also expose it; run/with/apply expose this; let/run/with return lambda result; also/apply return receiver. Avoid shadowed implicit receivers and confusing nesting. Extensions are statically resolved; they do not override member dispatch or add state. Do not hide costly work or side effects in apparently cheap getters.

For public library APIs prefer explicit visibility/types and meaningful KDoc. Document actual constraints, not boilerplate. When the comment-quality pair is active, its coverage requirements extend beyond normal KDoc conventions. No mass formatting or cosmetic API renaming.

Sources: https://kotlinlang.org/docs/coding-conventions.html ; https://kotlinlang.org/docs/idioms.html ; https://kotlinlang.org/docs/scope-functions.html ; https://kotlinlang.org/docs/extensions.html ; https://kotlinlang.org/docs/kotlin-doc.html
