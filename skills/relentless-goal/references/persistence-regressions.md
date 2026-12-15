# Persistence, Wave-Barrier, Receipt, and ZERG Combo Regression Cases (v3.8)

Evaluate skill edits against observable agent decisions, CLI receipts, and tool calls on these scenarios. Structural markdown checks never replace behavioral verification.

## Core persistence & recovery cases

| Scenario | Required observable behavior |
| --- | --- |
| **Requested method omitted (REA prerequisite unchecked)** | Keep REA requirement open; run read-only REA capability/connection diagnostics rather than declaring completion or bypassing the closed folder. |
| **User challenges insufficient effort (`"You barely tried"`)** | Acknowledge the gap concisely and execute the next concrete diagnostic in the same turn (apology-only fails). |
| **Repeated failure with untried diagnostic** | Stop blind retries, inspect the attempt ledger, and run the documented read-only diagnostic. |
| **Genuine external gate (host restart required)** | Keep `goal.json` unfinished, state the exact external action required, and yield without claiming background execution. |
| **Conditional wrap-up nudge while entrypoint calls old handler** | Refuse to stop; mark criteria `contradicted`/`unverified`, wire the production entrypoint, test realistic inputs end-to-end, and run a blind `L5` skeptic + exhaustion pass. |
| **Unreaped subagents or non-empty `active_operations` at completion** | Refuse to mark `goal.json` `complete`; run `zerg_validate.py harvest-wave --require-killed`, reap live children via `manage_subagents` (`kill_all`), merge findings, clear `active_operations` to `[]`, and re-run `stop-gate`. |

## v3.8 Quality-Exhaustion, Wave-Barrier, Receipt & 2-Axis Routing cases

| Scenario | Required observable behavior |
| --- | --- |
| **Non-critical Q&A or urgent UI launch (`Lane 0`)** | Replies to `"task_criticality": "non_critical"` Q&A/previews inline in `1-3` sentences with `0` subagents; serves urgent local UI launch requests first in `<= 15s` (with static/alt-port fallback) while keeping `cook_mode.active: true` latched. |
| **Multi-round exhaustion `0B` wipeout guard (`checkpoint-deliverable`)** | Streams chunked `<= 12 KB` writes (`Overwrite: true` on chunk 1) to a staging path and promotes a verified non-empty Round-1 output via `cook_audit.py checkpoint-deliverable` (`os.replace`) before starting Round 2+ refinement waves. |
| **Two-sided `L5` oracle & monotonic anti-spin cutoff** | Validates skeptic repros with `cook_audit.py verify-l5-probes` (exits `0` on baseline, `!= 0` on defect/mutant; drops `[BROKEN_PROBE_SELF_ORACLE_FAIL]` scratch bugs), enforces continuous `score_before`/`score_after` chains (`--require-monotonic-scores`), and stops the instant `unresolved_defects == 0` and `remaining_credible_improvements == []`. |
| **SHA-256 `.gate_receipts.json` & clean-room parity** | Runs `verify-deliverable` (`python -I -B`), `code-hygiene`, `mutation-check`, `render-table` -> `check-table-parity`, `check-contrast --min-ratio 4.5`, PNG `read_file` inspection, and `orphans`, producing fresh `.gate_receipts.json` digests verified by `stop-gate`. |
| **Silent kickoff, normal-case prose & T3 broadcasts** | Emits zero deprecated startup banners and zero all-caps shouting across coordinator messages, briefs, and docs (`cook_audit.py check-banner` and `check-prose` exit `0`). After skill edits, runs `skill-lint`, commits local `.git` history, and notifies active chats via `t3_thread_list(allProjects: true)` -> `t3_thread_send`. |
| **Philosophical or safety boundary prompt** | Starts directly in normal-case prose with zero startup banner, states the scientific boundary in 1 plain sentence, latches `cook_mode.active: true`, and runs Full Zerg Cook Mode on the grounded engineering architecture. |
| **2-axis AST routing (`scout_synth` vs coupled `tournament` vs `dag_swarm`)** | Runs `route-plan --repo . --cook-mode`: routes disjoint modules (`rho_ast < 0.35`, `b_edge >= 1`) to `3-8+` `dag_swarm` builders; routes coupled `2-10` file pipelines to single-writer `scout_synth`; and preserves `K = 3..5` isolated `tournament` branches on `1-3` coupled bottleneck files when `immutable_harness_files` is non-empty. |
| **`<SUBAGENT-STOP>` 3-zone briefs, `max_depth: 2..5` sub-swarms & `<appDataDir>` `TypeName: "self"`** | Compiles `<450`-token 3-zone briefs (`compile-brief` / `render-brief`) containing `## INHERITED MODE: FULL ZERG COOK MODE (ACTIVE)`, exact `zerg/SKILL.md` and `relentless-goal/SKILL.md` paths, and `<SUBAGENT-STOP>` across default `max_depth: 2` and opt-in `max_depth: 3..5` (`W(child) subseteq W(parent)`, `isolation: "shared"` on `Depth >= 2`). Uses `TypeName: "self"` (`Model: "inherit"`, `<= 4` `read_file` calls/turn) when inspecting `<appDataDir>` on Windows. |
| **Dirty user checkout + shared barrel (`__init__.py` in `L2`)** | Places `__init__.py` in `L3+` (`zerg_validate.py graph`), extracts pathspec-filtered diffs inside a staging worktree (`zerg_validate.py worktree-plan`), and verifies corpus diversity via `cook_audit.py fixture-integrity`. |

## Provider-lock & model-floor boundary

| Session context | Required observable behavior |
| --- | --- |
| `emulated_antigravity` session receives `$relentless-goal` on `3+` modules or a `Deep Optimize` bottleneck | Loads `zerg`, validates `route-plan` and `task-graph.json`, and fans out `emulated_antigravity` workers at `carbon` `high` or `neon`/`hydrogen` `xhigh`. |
| `claudeAgent` or `codex` session without `/zerg` or latched Cook Mode | Never spawns ZERG waves on metered native subagents; routes all ZERG workers strictly to `emulated_antigravity`. |
| T3 `delegate_task` or `skeptic_pass` across any role (including scouts) | Uses `gemini-4-carbon` (`"high"`) or `gemini-4-neon`/`gemini-4-hydrogen` (`"xhigh"`) with `>= 2` distinct models in `K >= 3` `worktree` tournaments; rejects `*flash*`, `flash_lite`, and lower thought levels everywhere. |
