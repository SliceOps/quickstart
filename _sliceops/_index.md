# _index — SliceOps quickstart corpus

> Load this first. Routes say WHERE to look — open only what the route names.

This repository is a **single repository (mono-repo product)**, so its corpus is a
`_sliceops/` **directory at the repo root** — DEC-0011_1, directory form. The code
(`src/`, `tests/`) stays outside the container; the container holds the audit plane.

## Routes

| If you need… | Open |
|---|---|
| the adoption decision | `30-decisions/DEC-0001-20260702-adopt-sliceops.md` |
| every decision in this corpus | `30-decisions/` (flat — lifecycle is in the prefix) |
| which slices exist and their status | `60-execution/65-in-flight/slice-tracker.md` |
| the evidence closing a merged slice | `70-outcomes/evidence/` |
| operating rules for agents | `_agents.md` — the root `../AGENTS.md` only points here |
| the spec version this corpus claims | `sliceops.json` |
| id counters (P9) | `.counters/` |
| the product itself | `../src/`, `../tests/` — deliberately tiny; the audit plane is the subject |
| the gate | `../.github/workflows/ci.yml` |

## Decades — reserved, complete, always present

`00-context/` · `10-insights/` · `20-conclusions/` · **`30-decisions/`** (flat) ·
`40-goals/` · `50-products/` · **`60-execution/`** (`61-priorities` `62-plans`
`63-dags` — plans and DAGs derived only, P5 — `64-fleet-agents` `65-in-flight`) ·
**`70-outcomes/`** · `99-archive/` (immutable, R10). Decades 80/90 are free space,
declared in `sliceops.json`'s `extensions`.

**All nine exist, always** (DEC-0023). Each one holds a readme saying what belongs
there, which rule is easy to get wrong there, and whether it is currently empty — so
what this corpus has *not* done yet is readable from the tree instead of guessed from
an absence. **An empty decade is a declared gap, not a defect.**

Reserved semantics: [naming.md §7](https://github.com/SliceOps/spec/blob/main/spec/latest/naming.md)
in the spec repository.

## Maintenance

Structural changes update this file in the same change — a broken route is a build
failure, not a suggestion. Point, never copy.
