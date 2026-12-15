# Reflection, APIs and data types

Use `UCLASS`, `USTRUCT`, `UENUM`, `UFUNCTION` and `UPROPERTY` where reflection is required. Check the matching generated header as the last include in a reflected header, `GENERATED_BODY` where required and the access section following it. Check specifier support against the selected UHT. A legal language type may be unusable as a Blueprint pin. Separate editability, Blueprint access, save policy and replication requirements.

Choose `FName` for identifiers with name semantics, `FString` for mutable strings and `FText` for localized display. Preserve text history and keys. Check `TArray` relocation and `TMap` or `TSet` mutation before retaining pointers or iterators. Never derive deterministic save or gameplay order from hash iteration.

A changed default can be masked by a serialized override. Compare native CDO, derived Blueprint and placed instance after a fresh load. On a signature change check serialized pin links and overrides. Rebuild consumers with the configured compiler and IDE context, including generated include paths. Do not silence a diagnostic until its source and actual build flags are reconciled.
