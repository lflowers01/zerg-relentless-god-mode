---
name: zerg
description: "Use when the user invokes zerg, /zerg, zerg mode, full zerg mode, zero effort rapid growth, mega swarm, zerg mega cook mode, full zerg epic mode, epic mode, full cook mode, mega cook, cook mode, insane mode, full insane mode, beast mode, full beast mode, zerg crazy mode, or god mode, or when a substantial task benefits from parallel multi-worker execution, candidate tournaments, multi-angle synthesis, iterative quality-exhaustion waves, or recursive subagent orchestration on emulated_antigravity."
---

# ZERG (Zero-Effort Rapid Growth)

Coordinate parallel `emulated_antigravity` worker waves across code, algorithms, proofs, UI, research, and technical docs.

## Shared Core Invariants

1. **Quality & silent kickoff:** Prioritize quality over speed (`better safe than suboptimal`) for post-delivery review by a `>=2x` stronger model and MIT first-principles audit. Start in normal-case prose with zero startup banner or shouting (`cook_audit.py check-banner`).
2. **Non-Flash model lock:** Route 100% of workers (including scouts) to `emulated_antigravity` on `gemini-4-carbon` (`"high"`), `gemini-4-neon` (`"xhigh"`), or `gemini-4-hydrogen` (`"xhigh"`), or native `Model: "inherit"`/`"pro"`. Never use `*flash*` or `flash_lite` (forbidden), and forbid lower thought.
3. **Write fence, `<= 12 KB` chunks & script hygiene:** Put `"Path"` before `"Content"`, keep writes `<= 12 KB` (`<= 18 KB`/turn; `Overwrite: true` on chunk 1, `Append: true` on `2..N`), edit only assigned paths (never `immutable_harness_files`), use `.py` scripts over `>3`-stmt `python -c` or `sleep`, and run verifications before `send_message`.

<!-- SUBAGENT-STOP: Leaf workers (depth >= 1 without child delegation) stop reading here and execute their compiled role brief -->

## 1. 5-Way Topology Router & Low-Disk Fallback

After `Lane 0` triage (`preflight-port` `<15s` decoupled UI launch), run `zerg_validate.py route-plan <spec.json> --repo . --cook-mode` and `host-preflight`:

| Topology | Routing Trigger | Execution Contract |
| --- | --- | --- |
| `scout_synth` | `rho_ast >= 0.35`, `2-10` coupled files, convergent | `3-5` read-only scouts (`scout-brief`) -> `1` writer (`read_many_write_one_pipeline`, `<= 10` files) -> `L5`. |
| `dag_swarm` | `rho_ast < 0.35`, `b_edge >= 1`, `3+` disjoint slices | `L1` `stub-contract` -> `3-8+` builders (`--min-fanout 3`, `<= 3` files/writer) -> `L3` barrel + `symbol-contract` -> `L4` -> `L5` `orphans`. |
| `tournament` | `1-3` coupled files + `immutable_harness_files` | `L1` oracle -> `K = 3..5` `worktree` proposers (`>= 2` models) -> `L3` `score-tournament` + `tournament-fuse` -> `L5`. |
| `synthesis_studio` | Non-coding specs, research, proofs (zero `git init`) | `L0` `prior_art_refs` -> `L1` math check -> `K = 3..5` drafts -> `L3` `blind-drafts` -> `L4` `render-table` -> `L5`. |
| `run_workflow` | Scripted multi-stage Python fan-out / pipeline sweeps | Orchestrate `agent`, `parallel`, `pipeline`, and `phase` stages in Python with non-Flash `emulated_antigravity` locks. |

- **Low-disk fallback & commit-charge gating:** When `free_disk_gb < 12.0` (`worktree-plan`/`route-plan`) or `host-preflight` flags memory pressure, switch from `worktree` to `isolation: "shared"` over disjoint `owned_writes`.

## 2. Sub-Swarms, T3 Rules, `L5` Flexibility & Domain Gates

- **Exact-path `SKILL.md` reads & delegation:** Every `Depth 1..N` brief (`compile-brief` / `render-brief`, `<450` tokens) MUST carry `Workflow mode: thorough verification (active)`, exact `read_file` paths to both `SKILL.md` files, and `<SUBAGENT-STOP>`. Validate via `zerg_validate.py delegation <wave.json> --cook-mode`.
- **T3 visibility & native scratch boundary:** Keep T3 `delegate_task` visible for unattended runs while confining native `invoke_subagent(TypeName="self")` writes to `<child-cid>/scratch/` (`TypeName: "self"` on `<appDataDir>`, `<= 4` reads/turn).
- **Child settle, rolling `>= 3` floor & no `ponytail`:** Call `t3_thread_organize(action="settle")` on child completion, keep a rolling `>= 3` worker floor on multi-slice work, and never load `ponytail` or `brainstorming` in Cook Mode.
- **Sub-swarms (`max_depth: 2` default; opt-in `3..5`):** Enforce `W(child) subseteq W(parent)`, disjoint sibling writes, `isolation: "shared"` on `Depth >= 2` (zero nested worktrees), and `harvest-wave --require-killed` + `manage_subagents` (`kill_all`) before `L3` or handoff.
- **`L5` flexibility & beta graduation:** Run `L5` as a `fanout == 1` singleton OR `3..5` disjoint shards / `Depth 1 -> Depth 2` `L5` falsifier swarms (`>= 2` clean passes for beta graduation).
- **Calm 1-sentence boundary & `[MCP-STEER]`:** Never refuse read-only workspace path/status lookups; state any factual limit in 1 normal-case sentence and execute 100% of valid local engineering. Honor timestamped `[MCP-STEER]` local relays and lead with a candid paragraph-1 verdict.
- **Domain CLI gates:** Run `stub-contract`, `tournament-fuse`, `verify-notebook-claims`, `verify-probe`, `check-benchmark`, `check-visual-dom`, `check-formal-proof`, `check-ml-quant`, `check-spatial-3d`, `check-uv-pdf`, `check-keybindings`, `orphans --asset-dirs --require-pbr`, `check-anchors`, and `check-payload`.

## 3. 28-Skill `pstack` + `formal-verify` Adapter

Route triggered `pstack` (`sharpen`, `reframe`, `blast-radius`, `architect`, `benchmark-checklist`, `statechart`, `create-verification-skill`, `interrogate`, `how`, `why`, `teach`, `correct`, `deslop`, `unslop`, `no-comments`, `no-prose`, `figure-it-out`, `show-me-your-work`, `ketchup`, `design-hillclimb`, `impeccable`, `animate`, `better-ui`) and `formal-verify` (`create-formal-verification-skill`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `setup`) skills to `emulated_antigravity` (`carbon` `high`, `neon`/`hydrogen` `xhigh`). Preserve `# ponytail:` and `Source read at <sha>` markers (`skill-lint --strict-ecosystem`), keeping copyleft `formal-verify` local-only outside MIT repos.

- **References:** [CLI Quick Ref](references/cli-quick-reference.md) | [Templates](references/templates.md) | [Hooks](references/hooks-and-guardrails.md) | `~/.agents/skills/relentless-goal/SKILL.md`.
