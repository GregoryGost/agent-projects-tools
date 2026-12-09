# Backup and restore security

- Inventory app-private files, DB, preferences, DataStore and external storage covered by cloud backup and device-to-device transfer. Inspect android:allowBackup, fullBackupContent and dataExtractionRules as applicable to API/target; do not assume allowBackup=false blocks every OEM device-transfer scenario.

- Exclude secrets, device-bound credentials and encrypted records whose keys cannot be restored unless an approved secure re-provision/recovery contract exists. Use no-backup storage where appropriate and correct include/exclude domains for both old/new rules.

- Keystore keys are generally device/app-bound; restored ciphertext may be unreadable. Handle missing keys and migration safely, do not reset user data or downgrade to plaintext silently. Distinguish backup from export/import and multi-device sync.

- Test backup/restore and device transfer on required environment with test data, missing key and reauthentication; inspect actual packaged rules and report unavailable OEM coverage.

## Primary sources

- https://developer.android.com/identity/data/autobackup
- https://developer.android.com/guide/topics/manifest/application-element
- https://developer.android.com/privacy-and-security/keystore
