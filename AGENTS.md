# Agent instructions — SliceOps quickstart

This repository runs on the SliceOps framework (spec v1.1.0). If you are an AI
agent working here, these rules are the contract:

1. **Every change is a slice**: one PR, one cohesive outcome. Claim a row in
   `70-execution/slice-tracker.md` before you start (next free `BL-01.SL-NNN`).
2. **Every slice is authorized by a DEC** in `10-decisions/accepted/` using the
   frontmatter of `DEC-001` as the template. Lifecycle values are exactly
   `proposed | ratified | superseded | deprecated`. DECs are append-only —
   never deleted, never silently rewritten.
3. **Ratification is a human act** (P3): a DEC only moves to `status: ratified`
   with a human-recorded `approver`. Agents propose; humans dispose. If more
   than one maintainer exists, `approver` must differ from `owner`.
4. **Every merged slice emits evidence**: a `*.evidence.json` file under
   `evidence/`, valid against the canonical evidence.v1 schema
   (https://sliceops.org/schemas/evidence/evidence.v1.schema.json), with
   `operationType: slice-merge`, all three check categories, at least one
   `decisionRefs` entry, and `provenance.sliceId` + `commitSha` pointing at the
   work commit.
5. **Run the gates before pushing**: `python3 -m unittest discover -s tests`
   and the toolkit validators (CI fetches them from SliceOps/toolkit; see
   `.github/workflows/ci.yml` for the exact invocation you can replicate).
6. **No secrets anywhere** — not in code, not in evidence, not in DECs (P7).
