# XML, JAXB and YAML

For Jakarta XML Binding (JAXB) check API and runtime implementation, generated models, namespaces, schema versions, adapters and context discovery. JAXB is not bundled with Java 21 or 25. Check absent versus nil, repeated elements and round trips through the actual provider.

Build the XML input through a hardened parser and restrict external DTD, schema and stylesheet access for each factory in use. For YAML choose a safe schema and restrict arbitrary tags, aliases, recursive structures, document size and duplicate keys. Exercise bounded failures without network access.
