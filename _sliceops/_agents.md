# _agents — behavior contract for the SliceOps quickstart corpus

This repository runs on the SliceOps framework, **spec v2.2.0**. If you are an AI
agent working here, these rules are the contract. Vendor-neutral (P11); the root
`AGENTS.md` is a thin pointer at this file (DEC-0011_5).

## Load order

1. `_sliceops/_index.md` — always, before searching anything (DEC-0010).
2. The route the index names. **Never sweep the corpus** — routed loading is P12.

## The loop

1. **Every change is a slice**: one PR, one cohesive outcome (P4). Claim a row in
   `60-execution/65-in-flight/slice-tracker.md` before you start — the next free
   coordinate under `SLC[n][a]SEC[n|A]BL[n]` (`naming.md` §5). Claim the id from
   `.counters/` first, re-scanning the corpus for the real maximum rather than
   trusting the counter file (P9, DEC-0008_5 rule 1).
2. **Every slice is authorized by a DEC** in `30-decisions/`, using
   `DEC-0001`'s frontmatter as the template. The folder is **flat**: lifecycle
   lives in the prefix — `DEC-P-` pending → `DEC-` approved → `DEC-D-` deprecated
   — never in subfolders. A state change renames the file and rewrites references
   in the same commit. DECs are append-only: never deleted, never silently
   rewritten.
3. **Approval is a human act** (P3): a record only moves to `status: approved`
   with a human-recorded `approver`. Agents draft; humans ratify. With more than
   one maintainer, `approver` must differ from `owner`. Self-ratification is
   permitted and must be **explicit**, never silent (DEC-0005).
4. **Every merged slice emits evidence**: a `*.evidence.json` under
   `70-outcomes/evidence/`, valid against the canonical evidence.v1 schema
   (https://sliceops.org/schemas/evidence/evidence.v1.schema.json), with
   `operationType: slice-merge`, all three check categories, at least one
   `decisionRefs` entry, and `provenance.sliceId` + `commitSha` pointing at the
   work commit.
5. **Run the gates before pushing**: `python3 -m unittest discover -s tests`, plus
   the toolkit validators and the naming validator (CI fetches both from
   SliceOps/toolkit — see `.github/workflows/ci.yml` for the exact invocation you
   can replicate locally).
6. **No secrets anywhere** — not in code, not in evidence, not in decisions (P7).

## Naming — do not improvise

`PREFIX-NNNN-YYYYMMDD-slug.md`, four-digit minimum counter, `created:` date,
immutable once written. One entity, one prefix; the canonical fourteen are
`DEC- INS- OUTC- CAP- GOAL- CONC- MM- CP- PRI- POL- REL- PREF- VAL- SESS-`.

**Never write**: three-digit counters (`DEC-002`), the dotted slice coordinate
(`BL-01.SL-002`), lifecycle subfolders (`accepted/`, `rfcs/`), the term "RFC" (a
proposal is a `DEC-P-`), or the retired statuses `proposed` / `ratified` /
`superseded`. This corpus carried all of those until 2026-07-30; the migration
table is in `DEC-0001`.

## Where a thing belongs

| Subject | Home |
|---|---|
| a decision about this repo | `30-decisions/` |
| which slices exist, their status | `60-execution/65-in-flight/slice-tracker.md` |
| what closed a merged slice | `70-outcomes/evidence/` |
| the code | `../src/`, `../tests/` — outside the container |

If a decade is absent, it is because this corpus has not needed it. Create it when
it has content; do not scaffold empty folders (DEC-0011_2, presence activates).
