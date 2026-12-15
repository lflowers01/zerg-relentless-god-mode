# Durable State and Handoff (`goal.json`)

Maintain one canonical checkpoint at `work/goals/<goal-slug>/goal.json` (or `<artifactDir>/scratch/goal.json` for zero-footprint runs), pairing it with `<goalDir>/.gate_receipts.json` and `task_graph_path` when running `zerg`. Update `goal.json` at real phase transitions (kickoff, Round-1 `checkpoint-deliverable`, wave harvest, final `L5` `stop-gate`).

## Canonical v3.8 `goal.json` schema (validated by `scripts/cook_audit.py stop-gate`)

```json
{
  "id": "parser-rfc-compliance-100x",
  "objective": "Achieve 100% RFC parity, zero malformed-input crashes, and >=95% mutation-kill coverage in engine/parser.py with zero added dependencies",
  "revision": 7,
  "status": "complete",
  "task_graph_path": ".gsd/specs/parser-rfc-compliance-100x/task-graph.json",
  "cook_mode": {
    "active": true,
    "sticky_until_explicit_disable": true,
    "inherit_to_subagents": true,
    "max_recursion_depth": 2,
    "deactivated_by_user": false
  },
  "scope_mode": "whole_project",
  "context_mode": "zero_shot_grounded",
  "prior_art_refs": ["scratch/prior-art/rfc-parser-precedents.md"],
  "project_dimensions_audited": [
    "lexer_state_machine_and_utf8_offsets",
    "ast_validator_and_rfc_parity",
    "malformed_input_recovery_and_cli_diagnostics",
    "adversarial_fuzz_and_mutation_suite"
  ],
  "constraints": [
    "Measure output quality, never speed: evaluate strictly on RFC compliance, malformed-input safety, mutation-kill coverage, and zero unresolved defects",
    "All Depth 1 and Depth 2 workers and skeptics run strictly on emulated_antigravity (carbon high or neon/hydrogen xhigh, never flash) with Full Zerg Cook Mode inheritance",
    "Promote Round-1 deliverable atomically via checkpoint-deliverable and run two-sided L5 falsification until remaining_credible_improvements is empty",
    "Zero new external dependencies"
  ],
  "scope_revisions": [],
  "criteria": [
    {
      "id": "C1",
      "acceptance": "Immutable RFC parity oracle, AST mutation-check suite, and realistic corpus locked before candidate edits",
      "status": "proven",
      "evidence": ["tests/test_parser_rfc_parity.py", "benchmarks/eval_parser_quality.py"]
    },
    {
      "id": "C2",
      "acceptance": "100% pass rate across 5,000 held-out adversarial inputs, >=95% mutation-kill score, zero orphan modules, and fresh SHA-256 gate receipts",
      "status": "proven",
      "evidence": ["benchmarks/results/cand_a_r2_quality.json", "scratch/skeptic_r2_report.md"]
    }
  ],
  "attempts": [
    {
      "hypothesis": "Explicit state-machine tokenizer + base-plus-delta tournament crossover eliminates silent truncation and malformed recovery bugs",
      "action": "Scored 3 isolated worktree candidates via score-tournament in Round 1, checkpointed engine/parser.py, and closed 4-byte UTF-8 column offsets in Round 2",
      "result": "Round 1 reached 0.984 adversarial parity; Round 2 reached 1.000 parity (up from 0.614 baseline) and 0.975 mutation-kill score",
      "evidence": "benchmarks/results/cand_a_r2_quality.json"
    }
  ],
  "deep_optimize": {
    "metric": "Adversarial RFC quality & parity pass rate (maximize, 0.0 to 1.0)",
    "baseline": {"value": 0.614, "verified": true},
    "best_verified": {"value": 1.0, "candidate_id": "CAND-A-R2"},
    "end_to_end_verified": true,
    "candidates": [
      {"id": "CAND-A", "mechanism": "Explicit state-machine + strict AST validator", "disposition": "tested"},
      {"id": "CAND-B", "mechanism": "Pratt parser + recovery table", "disposition": "tested"},
      {"id": "CAND-C", "mechanism": "Table-driven lexer + stack grammar", "disposition": "tested"}
    ],
    "skeptic_pass": {
      "independent": true,
      "provider": "emulated_antigravity",
      "model": "gemini-4-neon",
      "thought_level": "xhigh",
      "executed_commands": [
        "pytest -q tests/test_parser_rfc_parity.py",
        "python benchmarks/eval_parser_quality.py --adversarial --mutation-check",
        "python ~/.agents/skills/zerg/scripts/zerg_validate.py orphans --root . --src engine --entry engine/parser.py"
      ],
      "unresolved_defects": 0
    },
    "exhaustion_audit": {
      "rounds_completed": 2,
      "monotonic_score_check": true,
      "rounds": [
        {
          "round": 1,
          "question": "What specific flaw, unhandled edge case, weaker section, missing visual/runtime check, or architectural improvement can still make this output better?",
          "findings": ["Truncated 4-byte UTF-8 sequence inside quoted literal reported column off by 1"],
          "action": "Checkpointed Round-1 output, then ran targeted lexer byte-index fix and property fuzz tests",
          "verified_delta": "Adversarial pass rate rose from 0.984 to 1.000; mutation-kill rose from 0.925 to 0.975",
          "score_before": 0.984,
          "score_after": 1.0
        },
        {
          "round": 2,
          "question": "What specific flaw, unhandled edge case, weaker section, missing visual/runtime check, or architectural improvement can still make this output better?",
          "findings": [],
          "action": "Re-ran 5,000-input adversarial suite, verify-l5-probes two-sided oracle, orphan check, and blind neon xhigh L5 skeptic pass",
          "verified_delta": "1.000 parity held across all boundary classes; zero credible improvements remain",
          "score_before": 1.0,
          "score_after": 1.0
        }
      ],
      "remaining_credible_improvements": []
    },
    "stop_outcome": "target_verified"
  },
  "active_operations": [],
  "pending_input": null,
  "resume_when": "Completed; sticky cook_mode remains armed for follow-up turns",
  "next_action": ""
}
```

## Sticky `cook_mode`, `.gate_receipts.json`, checkpoints & wave reaping

1. **Sticky latch & silent normal-case prose:** Persist `cook_mode: {"active": true, "sticky_until_explicit_disable": true, "inherit_to_subagents": true, "max_recursion_depth": 2, "deactivated_by_user": false}` (or opt-in `"max_recursion_depth": 3..5` for hierarchical sub-swarms with `W(child) subseteq W(parent)` and `isolation: "shared"` on `Depth >= 2`) across turns with zero startup banners (`cook_audit.py check-banner <reply_file>`). Flip `cook_mode.active: false` ONLY on explicit user disable (`"deactivated_by_user": true` + non-empty `"deactivation_evidence"`).
2. **Atomic Round-1 checkpoint & SHA-256 receipts:** Promote the verified Round-1 staging output via `cook_audit.py checkpoint-deliverable <staging> --target <final>` before Round 2+ exhaustion passes so timeouts never leave a `0B` target. Deterministic CLI gates write SHA-256 execution records to `<goalDir>/.gate_receipts.json`; `close-goal` and `stop-gate` check live file digests and `size_bytes > 0` across `criteria[*].evidence` and `prior_art_refs`.
3. **`Lane 0` fast-paths, `L0` grounding & T3 broadcasts:** Answer `"task_criticality": "non_critical"` Q&A/previews inline in `1-3` sentences and open urgent local UI surfaces within `<= 15s`. On critical zero-shot runs, record `prior_art_refs` on disk before `L1` and audit `project_dimensions_audited` under `whole_project` unless `user_bounded`. Broadcast shared-skill edits via `t3_thread_list(allProjects: true)` -> `t3_thread_send`.
4. **Wave barrier & stop gate:** Reconcile child transcripts via `zerg_validate.py harvest-wave --require-killed` + `manage_subagents` (`kill_all`) so `active_operations == []`, and require exit `0` from `python scripts/cook_audit.py stop-gate <goal.json> --require-complete --require-cook-mode --require-exhaustion --require-monotonic-scores --json`.

## Allowed statuses & resume checklist

- **Goal `status`:** `active`, `waiting` (`>=1` live handle in `active_operations`), `needs_input`, `paused` (user-instructed only), `complete`.
- **Criterion `status`:** `proven` (on-disk `evidence` with `size_bytes > 0`), `in_progress`, `partial`, `unverified`, `contradicted`.
- **On resume:** Match prompt to `goal.json` (preserving active `cook_mode`), verify `.checkpoint_r1.json` and `active_operations`, and continue from `next_action`.
