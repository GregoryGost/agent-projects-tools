# Types, object model and representation

- Distinguish declared/effective type, object lifetime, scope, linkage and storage duration (automatic, static, thread and allocated, where supported). A pointer variable's lifetime does not extend its pointee's.
- Check complete versus incomplete types, integer promotions, array-to-pointer conversion, function prototypes and qualifiers. In C17 f() does not specify parameter types; in C23 empty parameters mean no parameters. Prefer prototypes with (void) for portable no-argument declarations.
- const qualifies access; modifying an object actually defined const through a cast is not valid. volatile is for documented observable accesses such as appropriate platform device registers, not thread synchronization. restrict is a real access contract, not a generic speed annotation.
- For structs/unions use member access and valid initialization; padding bytes, bit-field order, alignment and layout are not portable serialization formats. Avoid memcmp for semantic struct equality unless every representation byte and equality contract is guaranteed.
- Respect alignment, effective type and aliasing when accessing allocated storage. Character types can inspect object representation; bytewise copying is subject to valid ranges and object/type semantics. Union type-punning is not a universal portable numeric conversion and can encounter representation constraints.
- Flexible array members require valid enclosing-object layout, checked allocation and actual member capacity; sizeof(struct) is not payload length. Use offsetof and sizeof only in their documented domains.
- Static initialization and {0} are semantic initialization, not interchangeable with arbitrary memset of pointer/float/atomic objects. Check indeterminate values, uninitialized padding and trap/invalid representations using the selected edition.
- See pointers-and-aliasing.md, abi-and-ffi.md and CERT DCL/EXP/ARR in official-sources.md.
