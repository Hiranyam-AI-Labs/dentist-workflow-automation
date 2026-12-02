# Preserved server deployment

**Hosting status: retired and verified on 2 December 2026. Full backups stay encrypted locally under the explicit user-approved policy. See RETIREMENT_COMPLETION.md/PDF.**

dentist | VPS 72.62.198.241 | 2 December 2026

The user authorized retirement after Git preservation. The user explicitly approved source/manifests in Git with full backups encrypted locally. These verified local snapshots satisfy that revised preservation policy; encrypted payloads are never uploaded to Git.

| Control | Value |
| --- | --- |
| Encryption | AES-256-GCM; independent random nonce and HKDF-SHA256 salt per component |
| Key required | The exact original dg_online_hostinger SSH private-key FILE used on 2 December 2026 |
| Key retention | Keep a secure copy of that original private-key file even after SSH key rotation; it is never included in Git |
| Verification | Every part SHA-256, GCM tag and original compressed-stream SHA-256 authenticated before commit |
| Payload location | Ignored local .retirement-backups/2026-12-02 directory; ciphertext is not uploaded to Git |
| Git preservation | Existing source history plus non-sensitive manifests and recovery instructions only |
| Source retention | Server-only files are inside the local encrypted host snapshot |

## Recover the files

Install the free Python cryptography package, then run scripts/restore-server-retirement.py with the local backup directory's BACKUP_MANIFEST.json, --key-file pointing to the original private identity and --output pointing to a new local directory. The Git copy of the manifest is an integrity index; archive parts are stored only in the ignored local backup directory.

The utility decrypts archives only. Inspect host archives before extraction. Images can be restored using docker load; container exports preserve writable files but must be combined with recorded runtime settings. Restore the database custom dump with pg_restore only into an explicitly selected isolated destination. Never overwrite a shared production database.

## Preserved components

| Component | Encrypted payload MiB | Parts |
| --- | --- | --- |
| initial-host | 0.08 | 1 |
| images | 49.15 | 2 |
| initial-container-1 | 51.12 | 2 |
| final-host | 0.00 | 1 |
| final-container-1 | 0.00 | 1 |

The ciphertext archives include sensitive configuration and possibly project data. No plaintext credential, database row or private key is committed. Keep recovery access restricted to authorized project personnel.

Powered by Hiranyam AI Labs
