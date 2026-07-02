---
entity: DecisionRecord
status: ratified
created: 2026-07-02
updated: 2026-07-02
owner: anrasi
approver: anrasi
sensitivity: public
originating_slice: BL-01.SL-001
supersedes: []
superseded-by: null
conflicts-with: []
related-decs: []
topics: [audit-plane]
vocabulary-changes: []
consistency-check: "First DEC of this corpus: adopts the SliceOps framework (spec v1.1.0) for this repository and establishes its audit plane — decisions in 10-decisions/, slices in 70-execution/slice-tracker.md, evidence.v1 records in evidence/, and the toolkit consistency validators as a required CI gate. Nothing to conflict with; related-decs is empty because no other DEC exists yet. Single-maintainer context: self-ratification is recorded explicitly (approver == owner) per the P3 rule ratified in spec v1.1.0."
---

# DEC-001 — Adopt SliceOps for this repository

## TL;DR

This repository runs on the SliceOps framework, spec v1.1.0. Every change ships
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

1. **Framework**: SliceOps spec v1.1.0 (`https://github.com/SliceOps/spec`,
   `spec/v1.1.0/`). The 12 canonical principles apply as written.
2. **Audit plane of this repo**: `10-decisions/` (DECs, template lifecycle
   `proposed → ratified → superseded | deprecated`), `70-execution/slice-tracker.md`
   (one row per slice), `evidence/` (one `*.evidence.json` per merged slice,
   valid against the canonical `evidence.v1` schema).
3. **Gates**: the toolkit consistency validators (v0.2.1+, all checks) run in CI
   on every push and PR; the test suite is the functional gate; ratified DECs
   record their `approver` (P3, spec v1.1.0).

## Consequences

An engineer cloning this repo inherits a working audit plane, not instructions
to build one. The cost — a DEC, a tracker row, and an evidence record per change —
is the point: that overhead is the audit trail.
