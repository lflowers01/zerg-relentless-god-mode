---
name: relentless-goal
description: "Use when tackling substantial, multi-deliverable, or high-rigor tasks where quality depends on inspecting, testing, synthesizing, iteratively refining, or proving the result, even if the user does not name this skill, or when the user invokes relentless goal, zerg mega cook mode, full zerg epic mode, epic mode, full cook, full cook mode, mega cook, cook mode, insane mode, full insane mode, beast mode, full beast mode, zerg crazy mode, god mode, deep optimization, quality exhaustion, 100x, or proof of stopping. Skip trivial lookups."
---

# Relentless Goal

Drive deliverables to verified, monotonic quality gains with receipt-backed CLI gates, atomic Round-1 checkpoints, two-sided `L5` falsification, and zero spin.

## Shared Core Invariants

1. **Quality & silent kickoff:** Prioritize quality over speed (`better safe than suboptimal`) for post-delivery review by a `>=2x` stronger model and MIT first-principles audit. Start in normal-case prose with zero startup banner or shouting (`cook_audit.py check-banner`).
2. **Non-Flash model lock:** Route 100% of workers (including scouts) to `emulated_antigravity` on `gemini-4-carbon` (`"high"`), `gemini-4-neon` (`"xhigh"`), or `gemini-4-hydrogen` (`"xhigh"`), or native `Model: "inherit"`/`"pro"`. Never use `*flash*` or `flash_lite` (forbidden), and forbid lower thought.
3. **Write fence, `<= 12 KB` chunks & script hygiene:** Put `"Path"` first (`"Target"` before `"Replacement"` in `Edits`), keep writes `<= 12 KB` (`<= 18 KB`/turn; `Overwrite: true` chunk 1, `Append: true` `2..N`), edit only assigned paths (never `immutable_harness_files`), use `.py` scripts over `>3`-stmt `python -c`, `sleep`, or raw `blocked/*.txt` reads, and verify before `send_message`.

<!-- SUBAGENT-STOP: Leaf workers (depth >= 1 without child delegation) stop reading here and execute their compiled role brief -->

## 1. `Lane 0` Fast-Paths, 5-Way Routing & Settle Safety

- **`Lane 0` Q&A & `<15s` `preflight-port` UI launch:** Reply to `"task_criticality": "non_critical"` Q&A or previews inline in `1-3` sentences (`0` subagents, `cook_mode.active: true` latched). On urgent UI launch requests, run `cook_audit.py preflight-port` and serve/open the surface in `<15s` before background restarts or repo checks.
- **Calm 1-sentence boundary & candid verdict:** Never refuse read-only workspace lookups; state any limit in 1 calm sentence and execute 100% of valid local work. Trust timestamped `[MCP-STEER]` relays and state a candid paragraph-1 verdict.
- **5-way router & low-disk fallback:** Route via `zerg_validate.py route-plan` across `scout_synth`, `dag_swarm`, `tournament`, `synthesis_studio`, and `run_workflow`. When `free_disk_gb < 12.0` or `host-preflight --clean-stale-probes` flags pressure, switch from `worktree` to `isolation: "shared"` over disjoint `owned_writes`.
- **Lifecycle & cross-brain boundary (`max_recursion_depth: 2..5`):** Run `init-goal`, `reconcile-ops`, and `close-goal` + `stop-gate`. Keep T3 `delegate_task` visible; confine native `invoke_subagent(TypeName="self")` writes to `<child-cid>/scratch/` (use Python `pathlib` across `brain/<cid>/` dirs).
- **Safe child settle, `>= 3` floor & no `ponytail`:** Run `check-settle` (SQLite `completed_at` + `:48765/health`; never settle `thread:subagent:*` on `idle` alone) before `t3_thread_organize(action="settle")`, keep a `>= 3` worker floor, and skip `ponytail`/`brainstorming`.

## 2. Checkpoints, Domain CLI Gates & `.gate_receipts.json`

- **Yardstick, `stub-contract` & `mutation-check`:** Freeze `immutable_harness_files` (`stub-contract`), verify corpora (`fixture-integrity`), and run `mutation-check`.
- **Atomic `checkpoint-deliverable` & `tournament-fuse`:** Stream `Append: true` chunks to staging, promote Round 1 via `checkpoint-deliverable`, and fuse verified candidate deltas via `score-tournament` + `tournament-fuse`.
- **Clean-room, settle & provenance gates:** Run `code-hygiene`, `verify-deliverable` (`python -I -B`), `check-settle`, `audit-settled`, `render-table` + `check-table-parity`, `verify-notebook-claims`, `verify-probe`, `check-benchmark`, `check-anchors`, `check-payload`, and `check-prose`.
- **Domain verifiers:** Run `check-visual-dom`, `check-contrast --min-ratio 4.5`, `check-formal-proof`, `check-ml-quant`, `check-spatial-3d`, `check-uv-pdf`, `check-keybindings`, and `orphans --asset-dirs --require-pbr`.
- **28-skill `pstack` + `formal-verify` adapter:** Map triggered `pstack` and `formal-verify` checks to non-Flash `emulated_antigravity`, preserve `# ponytail:` and `Source read at <sha>` markers (`skill-lint --strict-ecosystem`), and keep copyleft `formal-verify` local-only outside MIT repos.

## 3. Flexible `L5` Falsification & Monotonic `stop-gate`

- **Flexible `L5` review:** After `harvest-wave --require-killed` and `reconcile-ops` (`active_operations == []`), run `L5` as `fanout == 1` OR `3..5` disjoint shards / `Depth 1 -> Depth 2` `L5` falsifier swarms (`neon`/`hydrogen` `xhigh` or `carbon` `high`).
- **Two-sided oracle & beta graduation:** Calibrate probes via `verify-l5-probes` / `verify-probe` (exit `0` on baseline, `!= 0` on defect/mutant) and require `>= 2` clean passes for beta graduation.
- **Monotonic `stop-gate` cutoff:** Enforce continuous `score_before`/`score_after` chains (`--require-monotonic-scores`) and SHA-256 `.gate_receipts.json` verification. Stop at `unresolved_defects == 0` and `remaining_credible_improvements == []` (`cook_audit.py stop-gate <goal.json> --require-complete --require-cook-mode --require-exhaustion`).
- **References:** [CLI Quick Ref](references/cli-quick-reference.md) | [Stop evidence](references/optimization-and-stop-evidence.md) | [Synthesis](references/any-prompt-synthesis-protocol.md) | [State](references/state-and-handoff.md) | [Regressions](references/persistence-regressions.md) | [Research](references/research-basis.md).
