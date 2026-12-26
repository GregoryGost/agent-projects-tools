# ServiceLoader and resources

Check provider class names and constructors against `META-INF/services` filenames and contents, plus module descriptors where applicable. Merge duplicate provider descriptors intentionally when shading. Verify every expected provider is discovered.

Use scoped resource adaptation only for reviewed formats. Do not rewrite arbitrary binary or signed resources. Check relative resource paths after renaming packages and duplicate Spring descriptors during assembly.
