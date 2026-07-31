# 30-decisions — Decisions — the audit plane (P1, P2)

**1 record(s).**

**Holds**: `DEC-` approved · `DEC-P-` pending · `DEC-D-` deprecated. Layer 1 frontmatter mandatory.

**Easy to get wrong**: **This folder is FLAT.** No `accepted/`, no `rfcs/`, no lifecycle subfolders — the state lives in the prefix, and a state change renames the file and rewrites every reference in the same commit. "RFC" is a retired term: a proposal is a `DEC-P-`.

Reserved semantics: `naming.md` §7 and DEC-0011. Scaffold completeness: DEC-0023.
