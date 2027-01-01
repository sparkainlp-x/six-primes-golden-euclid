<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Replication kit

Run `python3 replication-kit/run_replication.py` from the repo root.
It re-runs base + repair seed sets and prints scores and breaks.
Sealed seeds (20, hash in SEED-COMMITMENT.md) are held outside the
repo and released only after a replicator commits; a dry run on the
public seeds is not replication. Expected: 16/20 + 16/20,
repair 16/20 + 16/20, breaks C11/C12/C19/C20. Report with
REPORT-TEMPLATE.md, breaks included.
