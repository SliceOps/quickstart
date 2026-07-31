# 60-execution — Execution — the HOW in motion

**1 record(s).**

**Holds**: `61-priorities/` (`PRI-`, with `serves-goal:` and `rank:`) · `62-plans/` · `63-dags/` · `64-fleet-agents/` · `65-in-flight/`.

**Easy to get wrong**: **`62-plans/` and `63-dags/` are DERIVED ONLY** — computed from the slices' `depends_on` and re-rendered when the source changes, never hand-patched (P5). Hand-written strategy is a `DEC-` or a `GOAL-`, not a plan file. A plan must pass the **plan gate** before its slices execute (DEC-0020).

Reserved semantics: `naming.md` §7 and DEC-0011. Scaffold completeness: DEC-0023.
