# Slice tracker

One row per slice: date, PR, scope, authorizing DEC, evidence record.

Slice IDs use the canonical coordinate `SLC[n][a]SEC[n|A]BL[n]` — slice ∈ section
∈ block, letters as separators, no dots (`naming.md` §5). The optional one-letter
sub-slice suffix records a leaf that emerged *during* execution; never plan one
upfront (P5).

| Slice | Date | PR | Scope | DEC | Evidence |
|---|---|---|---|---|---|
| SLC0001SEC01BL01 | 2026-07-02 | (initial) | Adopt SliceOps: corpus scaffold (DEC-0001, this tracker, evidence record, CI gate) + `greet()` with tests | DEC-0001 | `_sliceops/70-outcomes/evidence/slc0001sec01bl01-adopt-sliceops.evidence.json` |
| SLC0002SEC01BL01 | — | — | **Yours.** See README "Your first slice" | DEC-P-0002 (you write it) | `slc0002sec01bl01-*.evidence.json` (you emit it) |

## Status

- `SLC0001SEC01BL01`: **shipped**.
- `SLC0002SEC01BL01`: **unclaimed** — the reader's slice.

## Sub-slice rate

0 of 1 shipped coordinates carries a sub-slice suffix. At planning time 0 is the
expected value: the suffix records what execution discovers, not what the plan
foresees (DEC-0014_4). A rate that climbs — especially into plannable work rather
than tooling and cleanup — means slices are being cut too coarse.
