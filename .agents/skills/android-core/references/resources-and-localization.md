# Resources and localization

- Use resource qualifiers and appropriate dp/sp units, string resources and plurals; do not concatenate translated fragments or assume left-to-right layout. Distinguish application and themed context; avoid retaining outdated resources across configuration changes.

- Check fallback/default resources, locale formatting and resource selection under dark mode, screen size, font scaling and RTL. Treat values and formatting as user-visible contracts.

- Keep large assets and decoded bitmaps bounded; select correct density and avoid unnecessary duplication. Compose-specific layout belongs to android-compose.

- Validate representative locales and configuration changes, long/large text and missing translations; do not introduce new languages or design requirements without scope.

## Primary sources

- https://developer.android.com/guide/topics/resources/providing-resources
- https://developer.android.com/guide/topics/resources/localization
