# Optional Antigravity Hooks & Runtime Guardrails

Pair `~/.agents/skills/zerg/scripts/zerg_validate.py` and `~/.agents/skills/relentless-goal/scripts/cook_audit.py` with Antigravity `hooks.json` so `emulated_antigravity` model locks, 2-axis AST routing, wave barriers, `.gate_receipts.json` checks, and deliverable-only `L5` stop gates hold deterministically.

## 1. `Stop` hook: receipt-backed `L5` gate, wave barrier & sticky Cook Mode

1. **Receipt-verified `L5` & anti-spin gate:** When `work/goals/active/goal.json` is `active`, block `NO_TOOL_CALL` termination unless waiting on a live handle in `active_operations`, paused on an external gate, or `complete` with fresh SHA-256 `.gate_receipts.json` entries, every criterion `proven` on disk (`size_bytes > 0`), `harvest-wave --require-killed` clean, a blind `Depth 1` `L5` pass (`>= 3` two-sided `verify-l5-probes` checks, `unresolved_defects == 0`), and `remaining_credible_improvements == []`.
2. **Silent kickoff, `checkpoint-deliverable` & T3 broadcasts:** Keep `cook_mode.active: true` latched silently across turns in normal-case prose with zero deprecated startup banners or all-caps shouting (`cook_audit.py check-banner`). Promote a verified Round-1 output via `cook_audit.py checkpoint-deliverable` before Round 2+ refinement waves, ground zero-shot prompts with `prior_art_refs`, and broadcast shared-skill updates across threads via `t3_thread_list(allProjects: true)` -> `t3_thread_send`.
3. **`Lane 0` fast-path (`"task_criticality": "non_critical"`):** Reply to status/clarification Q&A or quick metric previews inline in `1-3` sentences with zero subagents, and serve urgent local UI launch requests in `<= 15s` while keeping `cook_mode.active: true` armed.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python ~/.agents/skills/relentless-goal/scripts/cook_audit.py stop-gate work/goals/active/goal.json --require-complete --require-cook-mode --require-exhaustion || echo '{\"decision\":\"continue\",\"reason\":\"Missing SHA-256 gate receipts, unreaped subagents, unproven criteria, or incomplete Depth 1 L5 skeptic pass in goal.json.\"}'"
          }
        ]
      }
    ]
  }
}
```

## 2. `PreToolUse` hook: non-Flash lock, `<SUBAGENT-STOP>` briefs & `max_depth: 2..5`

1. **No polling & validated delegation:** Block standalone or looped `sleep`/`Start-Sleep` timers and `>3`-statement inline `python -c` strings (`cook_audit.py check-command`). Validate delegation waves via `zerg_validate.py delegation <payload.json> --cook-mode` to enforce `providerInstanceId == "emulated_antigravity"`, explicit `role`, strict non-Flash models (`gemini-4-carbon` `high`, `gemini-4-neon` `xhigh`, `gemini-4-hydrogen` `xhigh`, or native `Model: "inherit"`/`"pro"`), `isolation: "worktree"` + `>= 2` models on `K >= 3` tournaments, zero raw upload/control tags, and exact `SKILL.md` paths compiled via `compile-brief` / `render-brief` (`<SUBAGENT-STOP>`).
2. **`<appDataDir>` `TypeName: "self"`, `max_depth: 2..5` & wave reaping:** Use `TypeName: "self"` (`Model: "inherit"`, `<= 4` `read_file` calls/turn) whenever a worker reads `<appDataDir>` paths on Windows. Default recursion is `max_depth: 2`, with opt-in `max_depth: 3..5` (`swarms inside the swarms`): block child spawns from `depth == max_depth` leaves, keep `Depth >= 2` inside the shared `Depth 1` worktree (`isolation: "shared"`, zero nested worktrees, `W(child) subseteq W(parent)` and disjoint sibling writes at every depth), relay `>2 KB` logs via scratch paths + `<1,200`-char `send_message`, and run `zerg_validate.py harvest-wave <wave.json> --brain-root <dir> --require-killed` + `manage_subagents` (`kill_all`) before synthesis or handoff.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "delegate_task",
        "hooks": [
          {
            "type": "command",
            "command": "python ~/.agents/skills/zerg/scripts/zerg_validate.py delegation $TOOL_INPUT_FILE --cook-mode"
          }
        ]
      }
    ]
  }
}
```
