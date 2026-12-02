# Server retirement preservation preparation

Outcome: preserve this project before user-authorized server retirement. Capabilities: governance, deployment and recovery documentation. Existing source history is retained.

Full snapshots remain encrypted in the ignored local .retirement-backups directory. Only non-sensitive manifests and recovery documentation are committed. Automatic approval review rejected sensitive snapshot publication to Git; no server deletion is performed until the user explicitly approves that destination or revises the preservation condition.

Verification: every ciphertext-part SHA-256, AES-GCM tag and original compressed-stream digest is checked before the manifest commit; the pushed commit is compared with the remote branch. Synthetic round-trip and one-bit tamper rejection passed. No application behavior was changed or deployed.

Documentation: releases/server-retirement-2026-12-02/RETIREMENT_BACKUP.md and its synchronized PDF contain recovery steps and the exact archive inventory. Keep the original SSH private-key file for restoration; never commit it.

## Completion

The user explicitly approved source/manifests in Git with full backups encrypted locally. The selected VPS deployment was deleted and absence verified. The synchronized RETIREMENT_COMPLETION.md/PDF records the result; pre-deletion backup receipts and source history are preserved. No sensitive archive payload was uploaded.
