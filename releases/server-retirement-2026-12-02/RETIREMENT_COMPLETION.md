# VPS deployment retired

dentist | 2 December 2026 | VPS 72.62.198.241

**The selected hosted deployment has been deleted. Local source and authenticated recovery snapshots remain available.**

| Control | Verified record |
| --- | --- |
| User preservation decision | Source in Git, full sensitive backups encrypted locally |
| Pre-deletion Git source/manifest commit | 78ab973bd49405303d6e5cf67b7937800a0f9142 |
| Local full backups | .retirement-backups/2026-12-02/ |
| Backup manifest | releases/server-retirement-2026-12-02/BACKUP_MANIFEST.json |
| Recovery utility | scripts/restore-server-retirement.py |
| Recovery identity | Retain the exact original dg_online_hostinger private-key FILE; never commit it |
| Server services removed | dentist-ai-automation |
| Standalone containers removed | None |

The before-deletion source and backup records were committed and their remote branches verified. Full original directories, available images, container filesystems, final filesystem deltas, configuration and any dedicated database snapshot are encrypted locally. Sensitive archive payloads were not uploaded to Git.

The final fleet check preserved every unselected service specification and all 56 retained running container identities. All eight retained PostgreSQL instances were ready; no previously successful retained HTTPS route regressed. Shared databases, volumes, certificates and unrelated routing remain intact.

Initial full filesystem exports plus final delta archives represent the final stopped state. Restore the initial export, apply its final changed-file archive and recorded deleted_paths, and use the captured runtime metadata. The decryption utility produces archives only and never redeploys automatically.

Powered by Hiranyam AI Labs
