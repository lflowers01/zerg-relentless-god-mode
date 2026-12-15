# ZERG + Relentless Goal (v3.9)

I built `zerg` and `relentless-goal` to push multi-agent runs on `emulated_antigravity` and T3 Code way past single-pass output quality. Finishing a run fast means nothing if parallel writers tear shared schemas apart, low disk space crashes git worktree clones mid-wave, Round 2 timeouts wipe out the target file to `0B`, or dark-on-dark UI ships behind green test logs.

When you trigger God Mode (`zerg mega cook mode`, `full zerg epic mode`, `full cook`, `insane mode`, or `god mode`), both skills lock together as one protocol. Parallel workers spend compute on isolated or shared-fence candidates, first-principles math and AST mutation checks, atomic Round-1 checkpoints, clean-room deliverable extraction, domain verifiers, blind two-sided skeptic probes, and SHA-256 gate receipts until zero credible improvements remain.

## 5-way topology router and low-disk shared fallback

Splitting a coupled 4-file pipeline across 8 concurrent writers causes merge drift, while funneling 6 disjoint modules through 1 worker wastes parallel compute. `zerg_validate.py route-plan --repo . --cook-mode` inspects repository AST imports (`rho_ast`), bridge edges (`b_edge`), shared test fixtures, and available disk space before picking one of 5 execution topologies:

| Topology | Best fit | How multi-agent compute raises quality |
| --- | --- | --- |
| `scout_synth` | Coupled `2-10` file pipelines sharing schemas, fixtures, rollups, UI, and metrics (`rho_ast >= 0.35`) | Fans out `3-5` pure read-only scouts writing `<600`-token `ScoutBrief` contracts (`scout-brief`), feeds `1` cohesive writer (`read_many_write_one_pipeline`), and runs clean-room `verify-deliverable` + blind `L5` falsification. |
| `dag_swarm` | Multi-file features, packages, full-stack builds, test suites (`rho_ast < 0.35`, `b_edge >= 1`) | Freezes `L1` interface stubs via `stub-contract`, splits modules along bridge edges into pairwise-disjoint file sets (`3-8+` builders, `<= 3` files per writer), moves shared `__init__.py` or `index.ts` barrels to `L3+`, and runs `symbol-contract` and `orphans` checks. |
| `tournament` | `1-3` coupled bottleneck files (`rho_ast >= 0.35` preserved when `immutable_harness_files` exist), hard kernels, proofs, UI redesigns | Locks untouched `immutable_harness_files` in `L1`, runs `K = 3..5` isolated `worktree` candidates across `>= 2` models in `L2`, runs AST-deduped base+delta fusion via `score-tournament` and `tournament-fuse` in `L3`, and falsifies in `L5`. |
| `synthesis_studio` | Architecture memos, research reports, specs, study guides, outward writing | Grounds primary sources in `L0`, locks Python math and voice checks in `L1`, drafts `K = 3..5` expert-lens versions in `L2`, anonymizes drafts via `blind-drafts` for `L3` critique, renders tables via `render-table` in `L4`, and runs blind `L5` checks. |
| `run_workflow` | Scripted multi-stage Python fan-out, staged pipelines, or large file/module sweeps | Orchestrates `agent`, `parallel`, `pipeline`, and `phase` steps in Python while keeping 100% of workers on non-Flash `emulated_antigravity` models. |

When `free_disk_gb < 12.0` or `cook_audit.py host-preflight` detects Windows commit-charge or `MAX_PATH` pressure, `worktree-plan` and `route-plan` automatically switch multi-agent waves from full `worktree` clones to `isolation: "shared"` with strictly disjoint `owned_writes` per worker.

`Lane 0` handles non-critical turns (`"task_criticality": "non_critical"`) like status questions or quick metric previews inline in `1-3` sentences with `0` subagents while keeping `cook_mode.active: true` latched. Urgent local UI launch commands (`"open the dashboard in Firefox"`, `"launch the UI"`) run `cook_audit.py preflight-port` and serve or open the requested surface first in `<15s` before background daemon restarts or repo checks.

## Hard no-Flash lock, `<SUBAGENT-STOP>` briefs, and `max_depth: 2..5` sub-swarms

Every subagent and scout runs exclusively on `emulated_antigravity` so Claude and Codex quotas stay untouched. All `*flash*` models, `flash_lite`, auto model aliases, and sub-high reasoning tiers are blocked across every role including scouts (`[QUALITY_MODE_FLASH_MODEL]`, `[FORBIDDEN_FLASH_MODEL]`):

- **`gemini-4-carbon` (`thought_level: "high"`):** Default across `L0` scouts, cohesive builders, integration suites, remediation, and `L5` skeptics.
- **`gemini-4-neon` and `gemini-4-hydrogen` (`thought_level: "xhigh"`):** Used for architecture, `K = 3..5` tournament proposers, formal proofs, critics, and `L5` skeptics.

`zerg_validate.py compile-brief` (alias `render-brief`) generates `<450`-token 3-zone briefs starting with `Workflow mode: thorough verification (active)` and exact `read_file` paths to both `zerg/SKILL.md` and `relentless-goal/SKILL.md`. Both `SKILL.md` files place ~150 words of Shared Core Invariants (`"Path"` before `"Content"`, `<= 12 KB` per write and `<= 18 KB` per turn via `check-payload`, normal-case prose, and running verifications before `send_message`) above `<!-- SUBAGENT-STOP -->`, so leaf workers stop reading right there.

Default recursion caps at `max_depth: 2`, with opt-in `max_depth: 3..5` (`cook_mode.max_recursion_depth: 2..5`) when you ask to spawn swarms inside the swarms or when a subsystem splits into hierarchical sub-coordinators. Every depth enforces `W(child) subseteq W(parent)`, pairwise-disjoint sibling writes, shared `Depth 1` workspaces (`isolation: "shared"` on `Depth >= 2` with zero nested worktrees), and `<1,200`-char upward summaries. T3 `delegate_task` waves stay visible for unattended monitoring, while native `invoke_subagent(TypeName="self")` workers confine scratch writes to `<child-cid>/scratch/` and verify `check-settle` (SQLite `completed_at` + `:48765/health`) before calling `t3_thread_organize(action="settle")`. Before `L3` synthesis or completion, `zerg_validate.py harvest-wave` and `cook_audit.py reconcile-ops` verify every child transcript across the full tree and enforce `manage_subagents` (`kill_all`).

## v3.9 CLI verification matrix, domain gates, and flexible `L5` review

Every deliverable is built knowing a `>=2x` stronger frontier model and a first-principles MIT engineering audit review the finished output afterward. Pass 9 (`v3.9`) ships deterministic Python 3.10+ stdlib gates across both skills:

1. **Atomic Round-1 promotion and tournament fusion (`checkpoint-deliverable`, `score-tournament`, `tournament-fuse`, `stub-contract`):** Locks `L1` interface stubs, streams `>12 KB` files in `<= 12 KB` chunks (`Overwrite: true` on chunk 1) into staging, promotes Round 1 via `os.replace`, and grafts verified AST delta hunks across tournament candidates.
2. **Clean-room extraction, provenance, and benchmarks (`verify-deliverable`, `code-hygiene`, `verify-notebook-claims`, `check-benchmark`):** Unpacks fenced `### FILE:` blocks into a clean-room temp dir under `python -I -B`, guards seed test SHA-256 hashes, cross-checks prose/chart numbers against executed `.ipynb` and JSON outputs, and requires `>= 5` interleaved A/B benchmark runs.
3. **Domain verifiers (`check-visual-dom`, `check-contrast`, `check-formal-proof`, `check-ml-quant`, `check-spatial-3d`, `check-uv-pdf`, `check-keybindings`, `orphans --asset-dirs --require-pbr`):** Audits WCAG `>= 4.5:1` contrast (including 8-digit hex alpha) and DOM layout geometry, rejects `sorry`/`admit`/`axiom` proof placeholders, checks ML split leakage and walk-forward folds, catches 3D AABB Z-fighting and missing GLTF/GLB PBR materials, checks UV/PDF encoding integrity, and flags keybinding collisions.
4. **Flexible `L5` review and two-sided probes (`mutation-check`, `verify-l5-probes`, `verify-probe`):** Runs `L5` as a `fanout == 1` singleton or as `3..5` disjoint review shards / `Depth 1 -> Depth 2` `L5` falsifier swarms (`>= 2` clean passes for beta graduation). Every counterexample or mutation probe must exit `0` on the unmutated baseline and exit non-zero on the defect or mutant.
5. **SHA-256 execution receipts (`.gate_receipts.json`) and monotonic `stop-gate`:** Each gate appends `{gate, target_sha256, exit_code, receipt_sha256}` records to `.gate_receipts.json`. `close-goal` and `stop-gate` recompute live file hashes and require continuous monotonic round scores (`--require-monotonic-scores`) before stopping at `remaining_credible_improvements == []`.

## 28-skill `pstack` + `formal-verify` adapter and calm domain boundaries

Cook Mode latches silently in `goal.json` (`cook_mode.active: true`) across follow-up turns in plain normal-case prose (`cook_audit.py check-banner` blocks deprecated startup banners and `>90%` uppercase shouting) and never loads `ponytail` or `brainstorming`. Agents never refuse read-only local workspace path or status lookups; when a prompt mixes local engineering with an unsupported request, the agent states the factual limit in one calm normal-case sentence, honors timestamped `[MCP-STEER]` local relays, leads with a candid paragraph-1 engineering verdict, and executes 100% of the valid local engineering work.

When concrete triggers fire, `zerg` pairs the 28 installed `pstack` and `formal-verify` skills (`sharpen`, `reframe`, `blast-radius`, `architect`, `benchmark-checklist`, `statechart`, `create-verification-skill`, `interrogate`, `how`, `why`, `teach`, `correct`, `deslop`, `unslop`, `no-comments`, `no-prose`, `figure-it-out`, `show-me-your-work`, `ketchup`, `design-hillclimb`, `impeccable`, `animate`, `better-ui`, `formal-verify`, `create-formal-verification-skill`, `maintain-formal-verification-skill`, `maintain-verification-skill`, and `setup`) on `emulated_antigravity` (`carbon` `high`, `neon` `xhigh`, `hydrogen` `xhigh`). `skill-lint --strict-ecosystem` preserves `# ponytail:` and `Source read at <sha>` markers in user repos and keeps `GPL-3.0-only` `formal-verify` local-only outside MIT repositories.

## CLI quick reference

```bash
# 5-way AST routing, depth 1..5 graphs, <450-token briefs, stub/symbol contracts, wave harvest, orphans+PBR, and strict skill-lint
python skills/zerg/scripts/zerg_validate.py route-plan .gsd/specs/my-feature/route.json --repo . --cook-mode --json
python skills/zerg/scripts/zerg_validate.py graph .gsd/specs/my-feature/task-graph.json --cook-mode --min-fanout 3 --strict --json
python skills/zerg/scripts/zerg_validate.py compile-brief --role implementation --spec .gsd/specs/my-feature/task-002.json -o scratch/brief_002.md
python skills/zerg/scripts/zerg_validate.py scout-brief scratch/scout_a.json --max-tokens 600 --json
python skills/zerg/scripts/zerg_validate.py stub-contract --task-graph .gsd/specs/my-feature/task-graph.json --contract-manifest .gsd/specs/my-feature/contracts.json --phase pre-l2 --lock-manifest --json
python skills/zerg/scripts/zerg_validate.py delegation .gsd/specs/my-feature/wave1.json --cook-mode --min-fanout 3 --max-depth 3 --json
python skills/zerg/scripts/zerg_validate.py score-tournament scratch/candidates.json --run-tests --json
python skills/zerg/scripts/zerg_validate.py harvest-wave .gsd/specs/my-feature/wave1-handles.json --brain-root <brainDir> --require-killed --json
python skills/zerg/scripts/zerg_validate.py orphans --root . --src src --entry src/cli/main.py --asset-dirs assets --require-pbr --json
python skills/zerg/scripts/zerg_validate.py mcp-audit transcript.jsonl --mcp-root <mcpDir> --json
python skills/zerg/scripts/zerg_validate.py check-settle <threadId> --json
python skills/zerg/scripts/zerg_validate.py audit-settled --json
python skills/zerg/scripts/zerg_validate.py lattice-check .gsd/specs/my-feature/lattice.json --max-depth 3 --json
python skills/zerg/scripts/zerg_validate.py skill-lint skills/ --strict-ecosystem --mit-public-stage --json

# Preflight, Round-1 checkpoint, mutation/provenance/domain gates, ops reconciliation, and receipt stop-gate
python skills/relentless-goal/scripts/cook_audit.py host-preflight . --min-disk-gb 12.0 --json
python skills/relentless-goal/scripts/cook_audit.py preflight-port 8765 --fallback-port-range 8766 8799 --json
python skills/relentless-goal/scripts/cook_audit.py checkpoint-deliverable scratch/staging.md --target deliverable.md --json
python skills/relentless-goal/scripts/cook_audit.py tournament-fuse scratch/cand_a --inspirations scratch/cand_b scratch/cand_c --test-cmd "pytest -q" --ablate-hunks --json
python skills/relentless-goal/scripts/cook_audit.py mutation-check src/ --seed-dir seed/ --test-cmd "pytest -q" --json
python skills/relentless-goal/scripts/cook_audit.py verify-deliverable deliverable.md --seed-dir seed/ --test-cmd "pytest -q" --json
python skills/relentless-goal/scripts/cook_audit.py render-table metrics.json -o summary_table.md
python skills/relentless-goal/scripts/cook_audit.py check-table-parity deliverable.md metrics.json --json
python skills/relentless-goal/scripts/cook_audit.py verify-notebook-claims model.py metrics.json --deliverable deliverable.md --json
python skills/relentless-goal/scripts/cook_audit.py check-benchmark bench_results.json --min-trials 5 --json
python skills/relentless-goal/scripts/cook_audit.py check-visual-dom index.html --min-mean-y 20 --json
python skills/relentless-goal/scripts/cook_audit.py check-formal-proof proofs/ --json
python skills/relentless-goal/scripts/cook_audit.py check-ml-quant src/ --metrics-json ml_eval.json --json
python skills/relentless-goal/scripts/cook_audit.py check-spatial-3d scene_bounds.json --json
python skills/relentless-goal/scripts/cook_audit.py check-uv-pdf --page-png page1.png --json
python skills/relentless-goal/scripts/cook_audit.py check-keybindings . --src-dir src --asset-dir assets --json
python skills/relentless-goal/scripts/cook_audit.py check-anchors .gsd/specs/my-feature/spec.md . --json
python skills/relentless-goal/scripts/cook_audit.py check-payload scratch/write_calls.json --max-chunk-bytes 12288 --max-turn-write-bytes 18432 --json
python skills/relentless-goal/scripts/cook_audit.py verify-l5-probes scratch/probes.json --json
python skills/relentless-goal/scripts/cook_audit.py reconcile-ops work/goals/my-goal/goal.json --fix-in-place --json
python skills/relentless-goal/scripts/cook_audit.py stop-gate work/goals/my-goal/goal.json --require-complete --require-cook-mode --require-exhaustion --require-monotonic-scores --json
```

## Install and run the 197 unit tests

Clone the repository and run `install.py` with Python 3.10+ to install `zerg` and `relentless-goal` into `~/.agents/skills` plus any existing Claude, Codex, Gemini, OpenCode, Cursor, and T3 Antigravity skill directories:

```bash
git clone https://github.com/lflowers01/zerg-relentless-god-mode.git
cd zerg-relentless-god-mode
python install.py
```

Run all `197` standard-library `unittest` checks (`93` in `zerg` and `104` in `relentless-goal`):

```bash
python -I -B -m unittest discover -s skills/zerg/tests -v
python -I -B -m unittest discover -s skills/relentless-goal/tests -v
```

## Credits and license

`zerg` builds on early ideas from [rocklambros/zerg](https://github.com/rocklambros/zerg), rebuilt here for `emulated_antigravity`, T3 Code worktrees, 5-way AST-routed topologies, `max_depth: 2..5` recursive sub-swarms, `<SUBAGENT-STOP>` role briefs, `harvest-wave` barriers, and `relentless-goal` receipt-backed verification. Released under the [MIT License](LICENSE).
