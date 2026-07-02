# Slice tracker

One row per slice: date, PR, scope, authorizing DEC, evidence record.
Slice IDs use the canonical pattern `BL-NN[.SEC-NN].SL-NNN` (Block → Slice).

| Slice | Date | PR | Scope | DEC | Evidence |
|---|---|---|---|---|---|
| BL-01.SL-001 | 2026-07-02 | (initial) | Adopt SliceOps: corpus scaffold (DEC-001, this tracker, evidence record, CI gate) + `greet()` with tests | DEC-001 | `evidence/sl-001-adopt-sliceops.evidence.json` |
| BL-01.SL-002 | — | — | **Yours.** See README "Your first slice" | DEC-002 (you write it) | `evidence/sl-002-*.evidence.json` (you emit it) |

## Status

- BL-01.SL-001: **shipped**.
- BL-01.SL-002: **unclaimed** — the reader's slice.
