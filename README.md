# SliceOps Quickstart — Day 1

A minimal, clonable repository that already runs on the
[SliceOps framework](https://sliceops.org) (spec v2.2.0). Not a tutorial about
the framework — a working corpus you extend. In ~30 minutes you ship one slice
through the real loop:

```
slice  →  decision (DEC)  →  code + tests  →  evidence.v1 record  →  merge
```

with the real gates running in CI: the [toolkit](https://github.com/SliceOps/toolkit)
consistency validators (including schema validation of every evidence record),
the naming validator, the test suite, and a secrets scan.

## How the repo is laid out

The corpus lives in **`_sliceops/`** — a directory at the repo root, because this
is a single repository (DEC-0011_1). The code stays outside it. Folder numbers are
**canonical**, not arbitrary: the decades are reserved by the framework and mean
the same thing in every SliceOps corpus.

```
_sliceops/                 the audit plane
├── sliceops.json          spec pin — makes the adoption machine-detectable
├── _index.md              routes: read this first
├── _agents.md             the behavior contract for agents
├── 00-context/  10-insights/  20-conclusions/     empty here, each with a README
├── 30-decisions/          DecisionRecords, FLAT (lifecycle is in the prefix)
├── 40-goals/  50-products/                          empty here, each with a README
├── 60-execution/
│   └── 65-in-flight/      the slice tracker
├── 70-outcomes/
│   └── evidence/          one evidence.v1 record per merged slice
└── 99-archive/                                      empty here, immutable (R10)
src/ · tests/              the product — deliberately tiny
```

All nine decades are present, and **each one tells you what it is for**. Open
`40-goals/` and its README says no goals are recorded yet and what a `GOAL-` needs.
That is the point: you read what a corpus has *not* done yet from its tree, instead
of guessing whether a folder is missing because it is unused or because someone
forgot (DEC-0023). **An empty decade is a declared gap, not a defect.**

## What's already here (10 minutes — read in this order)

| Artifact | File | What it shows |
|---|---|---|
| The adoption decision | [`_sliceops/30-decisions/DEC-0001-20260702-adopt-sliceops.md`](_sliceops/30-decisions/DEC-0001-20260702-adopt-sliceops.md) | An approved DecisionRecord: frontmatter schema, prefix lifecycle, explicit `approver` (P3) |
| The slice ledger | [`_sliceops/60-execution/65-in-flight/slice-tracker.md`](_sliceops/60-execution/65-in-flight/slice-tracker.md) | One row per slice; `SLC0002SEC01BL01` is reserved for you |
| The evidence record | [`_sliceops/70-outcomes/evidence/slc0001sec01bl01-adopt-sliceops.evidence.json`](_sliceops/70-outcomes/evidence/slc0001sec01bl01-adopt-sliceops.evidence.json) | A valid `evidence.v1` record: all P6 categories + the P7 security gate, hash-anchored to `src/hello.py`, pointing at the work commit |
| The gate | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | CI fails if the corpus drifts: DEC schema, status enum, approver rule, naming grammar, evidence schema, tests, secrets |
| The product | [`src/hello.py`](src/hello.py) + [`tests/`](tests/) | Deliberately tiny — the audit plane is the subject here |

Verify the evidence yourself (third-party verification is the point):

```bash
shasum -a 256 src/hello.py
```

```bash
python3 -c "
import json, urllib.request, jsonschema
schema = json.load(urllib.request.urlopen('https://sliceops.org/schemas/evidence/evidence.v1.schema.json'))
record = json.load(open('_sliceops/70-outcomes/evidence/slc0001sec01bl01-adopt-sliceops.evidence.json'))
jsonschema.Draft202012Validator(schema).validate(record)
print('valid evidence.v1 record')
"
```

## Your first slice (20 minutes)

Use this repo as a template (button above) or clone it, then:

1. **Claim the slice.** In `_sliceops/60-execution/65-in-flight/slice-tracker.md`,
   fill the `SLC0002SEC01BL01` row: today's date, your scope (suggestion: add a
   `farewell(name)` function), status note.
2. **Write the decision first.** Copy `DEC-0001`'s frontmatter into
   `_sliceops/30-decisions/DEC-P-0002-<today>-<your-slug>.md` — note the
   **`DEC-P-` prefix**: that *is* the pending state, so the folder stays flat.
   Set `status: pending`, `originating_slice: SLC0002SEC01BL01`, and write
   TL;DR / Context / Decision / Consequences in a few lines each. Decision-first:
   the DEC exists before the code.
3. **Ship the change.** Implement it in `src/`, add a test in `tests/`, and run
   `python3 -m unittest discover -s tests` from the repo root until green.
4. **Approve.** Rename `DEC-P-0002-…` → `DEC-0002-…` (same number, same date —
   only the prefix moves), set `status: approved`, and record `approver:` — your
   handle. Single-maintainer self-approval is fine **because it is recorded**
   (P3, DEC-0005); with two maintainers, approver must differ from owner.
5. **Emit the evidence.** Copy the existing record to
   `_sliceops/70-outcomes/evidence/slc0002sec01bl01-<your-slug>.evidence.json` and
   update: `evidenceId` (lowercase — the schema requires it), the check results
   you actually ran, `decisionRefs: ["DEC-0002"]`,
   `provenance.sliceId: "SLC0002SEC01BL01"`, `provenance.commitSha` = the SHA of
   your work commit (`git rev-parse HEAD` after committing the work, then commit
   the record — evidence points at the work it evidences), and `artifacts[].hash`
   = `shasum -a 256` of the file you touched.
6. **Open the PR.** CI runs the whole gate. If your DEC is missing a field, its
   status is off-enum, an approved DEC lacks an approver, your filename breaks the
   naming grammar, or your evidence record doesn't validate — the build fails.
   That is the framework working.

## What the gate enforces

- **Consistency validators** (fetched from the toolkit, all checks): DEC
  frontmatter schema incl. the Layer-1 fields and the `approver` rule, status
  lifecycle enum, cross-reference symmetry, counter atomicity, count coherence,
  CI cost hygiene, and **evidence-schema**: every `*.evidence.json` validated
  against the canonical `evidence.v1` schema (a `slice-merge` record must carry
  functional, quality and security checks, a decision ref, and slice + commit
  provenance — the schema enforces it, not convention).
- **Naming validator** — the universal grammar `PREFIX-NNNN-YYYYMMDD-slug`,
  retired prefixes, lifecycle subfolders under decisions, and prefix/status
  mismatches.
- **Unit tests** — the functional evidence your record attests to.
- **gitleaks** — the P7 secrets gate (secrets never enter code or evidence).

The topic-tags check reports SKIPPED here (this corpus defines no topic taxonomy
yet) — visible, documented, not hidden.

## Migrated to v2 on 2026-07-30

This repo was authored against spec v1.1.0 and kept pre-v2 forms after v2.0.0
landed: `10-decisions/accepted/` and `rfcs/`, `70-execution/`, three-digit counters
(`DEC-001`), the dotted slice coordinate (`BL-01.SL-001`), and the retired
`ratified` status. All of it is now canonical. The full before/after table is in
[`DEC-0001`](_sliceops/30-decisions/DEC-0001-20260702-adopt-sliceops.md).

If you cloned this repo before that date, the alias table in
[`naming.md` §9](https://github.com/SliceOps/spec/blob/main/spec/latest/naming.md)
maps every old form to its canonical one.

## Where to go next

- **The spec** — principles, glossary, IP boundary:
  [github.com/SliceOps/spec](https://github.com/SliceOps/spec) ·
  [sliceops.org/framework](https://sliceops.org/framework)
- **The layout** — the container and its decades, and why the numbers are fixed:
  [spec/reference/project-structure](https://github.com/SliceOps/spec/tree/main/reference/project-structure)
- **The evidence format** — prose spec + golden examples:
  [spec/reference/evidence](https://github.com/SliceOps/spec/tree/main/reference/evidence)
- **The toolkit** — the validators this repo runs, usable on any corpus:
  [github.com/SliceOps/toolkit](https://github.com/SliceOps/toolkit)
- **Working with AI agents** — this repo ships [`AGENTS.md`](AGENTS.md); point
  your agent at it and the loop above becomes its contract.

## License

MIT (see [LICENSE](LICENSE)). The SliceOps spec itself is CC BY 4.0 + MIT —
see [sliceops.org/license](https://sliceops.org/license).
