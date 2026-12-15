# Stop Evidence, Post-Delivery Audit Standard, Quality-Exhaustion Loops, and CLI Audit Reference (v3.9)

Drive real end-to-end deliverable quality while holding user constraints fixed. **Measure output quality, never speed:** score candidates strictly on correctness parity, boundary completeness, defect elimination, AST mutation-kill rate, rendered runtime legibility, `0.0%` table and operator parity, and mathematical precision.

## 1. Lock the yardstick, ground `L0` & checkpoint Round 1

1. **`Lane 0` fast-paths & zero-shot `L0` grounding:** Reply to `"task_criticality": "non_critical"` status/preview/question turns inline in `1-3` sentences with `0` subagents, and serve urgent local UI launch requests first within `<= 15s` while keeping `cook_mode.active: true` latched. On substantive zero-shot prompts (`context_mode: "zero_shot_grounded"`), dispatch parallel `L0` scouts (`gemini-4-carbon` `high`; never `*flash*`) before `L1` to save prior art, reference images, and papers to disk (`prior_art_refs` in `goal.json`).
2. **Immutable test suites, realistic fixtures & `mutation-check`:** Freeze parity tests, property checks, and benchmark graders in `immutable_harness_files` before candidate edits, verify corpora with `cook_audit.py fixture-integrity <path> --max-duplicate-ratio 0.20 --min-lines 200`, and run `cook_audit.py mutation-check` so tests fail on mechanical AST mutants.
3. **Atomic Round-1 `checkpoint-deliverable` (`0B` wipeout fix):** Write `>12 KB` outputs in `<= 12 KB` chunks (`Overwrite: true` on chunk 1, `Append: true` on chunks `2..N`) into a staging file only. Before launching Round 2+ refinement waves, run `cook_audit.py checkpoint-deliverable <staging_path> --target <final_path> --json` to verify non-empty (`>0B`), fence-balanced syntax and atomically promote Round 1 via `os.replace`.
4. **Whole-project scope (`scope_mode: "whole_project"`):** Unless user-bounded (`"scope_mode": "user_bounded"` + `"user_scope_boundary"`), audit every project dimension (`project_dimensions_audited`): web (perf, visual design, responsive UX, WCAG `>= 4.5:1` contrast, `0` console errors), games/3D (core loop, `1:1` models with zero Z-fighting, controls, HUD, audio, lighting), code/data (invariants, concurrency, security, unbiased metrics, tests), and docs/specs (math, citations, `render-table` parity, plain prose).

## 2. 2-axis routing, base+delta crossover & `<SUBAGENT-STOP>` briefs

- **2-axis AST routing (`route-plan --repo . --cook-mode`):** Route disjoint multi-module work (`rho_ast < 0.35`, `b_edge >= 1`) to `3-8+` parallel `dag_swarm` builders (`<= 3` files/writer, `--min-fanout 3`). Route coupled `2-10` file shared-schema pipelines (`rho_ast >= 0.35`) to `scout_synth` (`3-5` read-only scouts + `1` cohesive writer). Preserve `K = 3..5` isolated `worktree` `tournament` branches (`>= 2` distinct non-Flash models at `high`/`xhigh`) on `1-3` coupled bottleneck files whenever `immutable_harness_files` is non-empty, then run `zerg_validate.py score-tournament` and `cook_audit.py tournament-fuse` for AST-deduped base+delta `L3` crossover.
- **`<450`-token 3-zone briefs, sub-swarms (`max_depth: 2..5`) & wave barriers:** Compile `Depth 1..N` (`cook_mode.max_recursion_depth: 2` default; opt-in `3..5` `swarms inside the swarms` under `W(child) subseteq W(parent)` and `isolation: "shared"` on `Depth >= 2`) briefs via `zerg_validate.py compile-brief` / `render-brief` with `## INHERITED MODE: FULL ZERG COOK MODE (ACTIVE)`, exact paths to both `SKILL.md` files, and `<SUBAGENT-STOP>`. Run `zerg_validate.py harvest-wave <wave.json> --brain-root <dir> --require-killed` and `manage_subagents` (`kill_all`) before advancing.

## 3. Two-sided `L5` falsification & `.gate_receipts.json` CLI suite

Every finished deliverable faces review by a `>=2x` stronger frontier model and a first-principles MIT professor. Confirm `active_operations == []`, then dispatch one blind `Depth 1` read-only `emulated_antigravity` `L5` skeptic (`neon`/`hydrogen` `xhigh` or `carbon` `high`, zero persona roleplay) running `>= 3` executable probes on **the shipped deliverable**:

1. **Two-sided probe calibration (`verify-l5-probes`):** Every `L5` counterexample or mutation probe must exit `0` on the unmutated baseline/reference (pruning `[BROKEN_PROBE_SELF_ORACLE_FAIL]` scratch bugs) and exit `!= 0` on the defect or mutant (`[VACUOUS_PROBE_MISSED_MUTANT]` rejected).
2. **Clean-room extraction & code hygiene:** Run `cook_audit.py code-hygiene` and `cook_audit.py verify-deliverable <deliverable.md> --seed-dir <dir> --test-cmd "<cmd>"` (`python -I -B`, guarding baseline seed test SHA-256 digests), verify `zerg_validate.py symbol-contract --root .` and `orphans`, and inspect rendered UI/3D PNGs with `read_file`.
3. **Deterministic receipt-emitting `cook_audit.py` gates (`<goalDir>/.gate_receipts.json`):**
   - `cook_audit.py render-table <metrics.json> [--notes-json <notes.json> --precision 4 -o <table.md>]` + `check-table-parity <deliverable.md> <metrics.json>`: Enforce `0.0%` numeric cell and `<`/`>` operator parity.
   - `cook_audit.py check-contrast <html_or_css_file> --min-ratio 4.5`: Verify alpha-composited and inherited WCAG `>= 4.5:1` luminance contrast.
   - `cook_audit.py check-prose <path> [--forbid <term> ...]` + `check-banner <reply>`: Enforce `voice-dna.md` rules, zero local path leaks, and normal-case prose.
   - `cook_audit.py stop-gate <goal.json> --require-complete --require-cook-mode --require-exhaustion --require-monotonic-scores --json`: Recompute live deliverable SHA-256 digests against `.gate_receipts.json` and enforce completion.

## 4. Monotonic anti-spin cutoff & `Gotchas` reference

Log each refinement round in `deep_optimize.exhaustion_audit` with continuous `score_before`/`score_after` values (`len(rounds) == rounds_completed`, `>= 1` accepted round, reverting regressive edits). Continue only while verified deliverable defects or measurable improvements remain; the instant `unresolved_defects == 0` and `remaining_credible_improvements == []`, **stop immediately**.

| Gotcha | Prevention & deterministic fix |
| --- | --- |
| **Round 2+ timeout leaving `0B` target output** | Write chunks to staging and promote Round 1 atomically via `cook_audit.py checkpoint-deliverable` before Round 2+. |
| **Manual table drift or inverted `<`/`>` thresholds** | Render tables via `cook_audit.py render-table` and verify magnitudes + inequality operators via `check-table-parity`. |
| **Broken scratch probes spinning `exhaustion_audit`** | Validate probes with `cook_audit.py verify-l5-probes` and stop at `0` real deliverable defects (`[EXHAUSTION_SPIN_DETECTED]`). |
| **Premature `L3` synthesis on reactive child wakeup** | Run `zerg_validate.py harvest-wave <wave.json> --brain-root <dir> --require-killed` before merging or closing. |
| **Self-attested `goal.json` without gate execution** | Run the real CLI gates so fresh SHA-256 records populate `.gate_receipts.json` before `close-goal` / `stop-gate`. |
