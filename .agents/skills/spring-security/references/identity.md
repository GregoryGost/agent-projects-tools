# Token and method boundaries

For OAuth2 resource servers validate the trusted issuer, permitted algorithms, signature, audience and time bounds using the supported decoder and key rotation policy. Map scopes and roles explicitly. Reject missing required claims. Check 401 versus 403 and avoid logging credentials.

Verify method security enablement, proxy invocation and per-object checks. Use supported security context delegation for executor work, restore prior state and test cancellation. For reactive work verify subscriber context across scheduler changes. Mock users do not validate real decoder or key selection.
