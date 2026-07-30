---
entity: DecisionRecord
status: approved
kind: constitutive
created: 2026-07-02
updated: 2026-07-30
owner: anrasi
approver: anrasi
sensitivity: public
originating_slice: SLC0001SEC01BL01
supersedes: []
superseded-by: null
conflicts-with: []
related-decs: []
topics: [audit-plane]
vocabulary-changes: []
consistency-check: "First DEC of this corpus: adopts the SliceOps framework for this repository and establishes its audit plane — the `_sliceops/` container (DEC-0011_1, directory form: this is a single repository), decisions in `30-decisions/` (flat), the slice ledger in `60-execution/65-in-flight/`, evidence.v1 records under `70-outcomes/evidence/`, and the toolkit consistency validators as a required CI gate. Nothing to conflict with; related-decs is empty because no other DEC exists yet. Single-maintainer context: self-ratification is recorded explicitly (approver == owner) per P3. Migrated from spec v1.1.0 to v2.2.0 on 2026-07-30 — see the Migration note below; the decision itself is unchanged, only its form."
---

# DEC-0001 — Adopt SliceOps for this repository

## TL;DR

This repository runs on the SliceOps framework, spec v2.2.0. Every change ships
as a **slice** (one PR, one cohesive outcome), authorized by a **DecisionRecord**
like this one, and closed with a machine-validatable **evidence.v1 record**. CI
enforces the corpus with the toolkit's consistency validators — an inconsistent
audit plane fails the build.

## Context

This is the SliceOps quickstart: a minimal, clonable corpus whose purpose is to
let an engineer experience the slice → decision → evidence → merge loop in about
30 minutes, with the real gates running (not a mock). The framework's rule is
that adoption itself is a decision — so the first DEC of any SliceOps corpus
records the adoption.

## Decision

1. **Framework**: SliceOps spec v2.2.0 (`https://github.com/SliceOps/spec`,
   `spec/latest/`). The 12 canonical principles apply as written.
2. **Container**: this is a single repository (a mono-repo product), so the
   corpus lives in a **`_sliceops/` directory at the repo root** — DEC-0011_1,
   directory form. `sliceops.json` pins the spec version and makes the adoption
   machine-detectable.
3. **Audit plane of this repo**, on the canonical decades (DEC-0011_2):
   - `30-decisions/` — DecisionRecords, **flat**. Lifecycle lives in the prefix
     (`DEC-P-` pending → `DEC-` approved → `DEC-D-` deprecated), never in
     subfolders.
   - `60-execution/65-in-flight/slice-tracker.md` — one row per slice.
   - `70-outcomes/evidence/` — one `*.evidence.json` per merged slice, valid
     against the canonical `evidence.v1` schema.
4. **Gates**: the toolkit consistency validators (all checks) and the naming
   validator run in CI on every push and PR; the test suite is the functional
   gate; approved DECs record their `approver` (P3).

## Consequences

An engineer cloning this repo inherits a working audit plane, not instructions
to build one. The cost — a DEC, a tracker row, and an evidence record per change —
is the point: that overhead is the audit trail.

## Migration note (2026-07-30)

This corpus was authored against spec v1.1.0 and kept pre-v2 forms after v2.0.0
landed. The decision above is unchanged; its **form** was migrated per
`naming.md` §9 (alias tables):

| Pre-v2 | v2.2.0 canonical | Rule |
|---|---|---|
| `10-decisions/accepted/`, `10-decisions/rfcs/` | `_sliceops/30-decisions/` (flat) | DEC-0011_2 decades; DEC-0008_5 flat decisions; "RFC" is a retired term |
| `70-execution/slice-tracker.md` | `_sliceops/60-execution/65-in-flight/slice-tracker.md` | DEC-0011_4 — `65-in-flight/` holds slice ledgers |
| `evidence/` at the repo root | `_sliceops/70-outcomes/evidence/` | DEC-0011_2 |
| `DEC-001-adopt-sliceops.md` | `DEC-0001-20260702-adopt-sliceops.md` | universal grammar `PREFIX-NNNN-YYYYMMDD-slug` (DEC-0008_5) |
| `status: ratified` | `status: approved` | v2 lifecycle enum |
| `BL-01.SL-001` | `SLC0001SEC01BL01` | slice coordinate, `naming.md` §5 (DEC-0008_6, DEC-0014) |
| (no `kind:`) | `kind: constitutive` | DEC-0008_3 — adopting a framework is constitutive for the adopting corpus |

`created:` and the record's number are immutable and were preserved. The evidence
record's `commitSha` and artifact hash still point at the original work commit —
the migration changed no code.

DEC-0011 does not assign a decade to evidence records. `70-outcomes/evidence/` is
this corpus's reading (evidence records what happened), declared here rather than
assumed. If the framework later assigns one, this corpus follows it.
