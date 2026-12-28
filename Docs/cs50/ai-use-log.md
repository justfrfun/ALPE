# AI-use log

This log records AI assistance for the ALPE CS50 MVP. Update it as work
continues; the student reviews AI-assisted code and writes the core
implementation. The final README should accurately disclose AI assistance.

## December 27, 2026

| File or artifact | AI assistance | Review/status |
| --- | --- | --- |
| `.specify/memory/constitution.md` | Claude specified the v1.1.0 amendment; Codex applied it and prepared the history restoration. | Amendment approved and committed at `1aaf0c9`; restoration follows Claude's correction. |
| `Docs/00_Overview.md` | Codex synchronized the implementation constraints with Claude's amendment. | Committed at `1aaf0c9`. |
| `Docs/ALPE_Architecture.mmd` | Codex synchronized the technology labels with Claude's amendment. | Committed at `1aaf0c9`. |
| `README.md` | Codex added the CS50-scope note (not the final submission README). | Committed at `1aaf0c9`. |
| `specs/001-alpe-mvp/spec.md` | Codex synchronized the scope notes with the amendment. | Committed at `1aaf0c9`. |
| `contracts.py` | Codex generated frozen dataclasses and constants to Claude's specification; updated the optional Action operation default after review. | Student reviewed and approved; commits `45b40fd`, `0305224`. |
| `schema.sql` | Codex generated SQLite tables and constraints to Claude's specification; added the approved policy-denial execution constraint. | Student reviewed and approved; temporary SQLite tests passed; commits `b179ae9`, `0305224`. |
| `db.py` | Codex generated connection, initialization, and approved demo-seed helpers; no audit insertion or policy logic. | Student reviewed and approved; temporary initialization and seed tests passed; commit `b179ae9`. |
| `.gitignore` | Codex added the local database exclusion following Claude's review. | Student approved; Git ignore check passed; commit `0305224`. |
| Temporary verification scripts (not committed) | Codex checked data contracts, database initialization, seed idempotence, schema constraints, and Git ignore behavior. | All reported checks passed; not the student's core workflow tests. |
| `requirements.txt` | Codex prepared the minimal Flask dependency list based on the confirmed stack. | No additional third-party packages added. |
| `Docs/cs50/build-plan.md`, `Docs/cs50/day-1-package.md` | Claude authored the plans; Codex copied the recovered planning snapshots. | Source wording preserved. |
| `Docs/cs50/day-1-addendum.md` | Codex documented later confirmed decisions and Claude's correction without rewriting the original plans. | Records approved Day 1 decisions. |
| `Docs/cs50/ai-use-log.md` | Codex drafted this log from actual Day 1 work and commit history. | Student should keep it updated and verify it for the final README. |

No resolver, PDP, pipeline, audit-insert function, or student core workflow
tests were generated in Day 1.
