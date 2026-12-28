# Day 1 decisions and corrections

December 27, 2026

`build-plan.md` and `day-1-package.md` are copies of Claude's planning
snapshots from December 27, 2026. They are preserved as written. This addendum
records later confirmed decisions and corrections; it takes precedence over
conflicting wording or older checklist status in the snapshots.

## Branch and submission approach

- Build the CS50 version on the `cs50-mvp` branch of the existing ALPE repository.
- Keep CS50 planning documents under `Docs/cs50/`.
- Tag the constitution amendment `v0.2-cs50-scope` (created at `1aaf0c9`).
- Preserve `main` and the original `v0.1-architecture` tag.
- Tag the final CS50 state `cs50-submission` when complete. Copy or clone the
  branch contents into the CS50 submission project folder/repository without a
  nested `.git` directory.

## Constitution correction (Claude, Day 1 package revision 4)

Section 2.1: add the new Sync Impact Report above the existing v1.0.2 report;
keep the old report below it, do not replace it. Copy the old report from
`main`. No change to the governing principles or version is required for this
restoration.

## Confirmed Day 1 implementation details

- The proposed reason, failure, and outcome constants in section 3 of the
  Day 1 package and the proposed seed data in section 4 were approved.
- The three immediate review fixes were approved and committed in `0305224`:
  ignore `alpe.db`, default `Action.operation` to `None`, and require
  `execution_stage = 'not_attempted'` when `outcome = 'POLICY_DENY'`.
  The SQL constraint applies to newly initialized databases.
- The fourth review finding is deferred to Day 3: copy mutable dictionaries
  when constructing the PolicyRequest in the student-written pipeline.
- The initial database schema and seeding were verified in a throwaway
  database. No persistent demo database or test script was committed.

## Roles and next handoff

Claude provides architecture, specifications, review, and acceptance tests.
Codex generates only the approved boilerplate and housekeeping. The student
writes the resolver, PDP, pipeline, audit insertion, core workflow tests, and
final submission README. Day 2 starts with the student writing
`resolver.py` and `pdp.py` against Claude's signatures and acceptance tests.
