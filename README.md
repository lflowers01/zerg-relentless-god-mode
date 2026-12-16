# ZERG + Relentless Goal

I built `zerg` and `relentless-goal` because single-pass coding agents kept breaking on real multi-file projects. They'd jump into edits before checking prior art, forget half my earlier instructions after two follow-up messages, trap subagents in mute silos, or call a task done the second a weak unit test turned green.

These two skills work as one setup. Both ship with Python 3.10+ standard-library CLI scripts so orchestration rules, task ledgers, and completion gates get enforced by real code.

## What they do together

`zerg` runs parallel orchestration. It measures how tightly coupled your files are, picks the leanest workflow topology (read-only scouts feeding one writer, parallel module builders, staged pipelines, or isolated tournament branches), connects sibling subagents so they can coordinate across shared interfaces without clobbering each other's files, and verifies every worker settled cleanly before merging.

`relentless-goal` runs state tracking and empirical verification. It keeps every user instruction and task in `goal.json`, writes atomic checkpoints so a mid-run crash can't wipe a working build, runs mutation, clean-room, and live runtime checks against the output, and refuses to quit on blockers until verification proves the result holds up.

## Five agent failure modes they fix

1. **Coding blind before checking prior art (`>= 1%` `L0` research gate).** Whenever web search, papers, open-source prior art, or visual/code references have even a `>= 1%` chance of helping, `zerg` runs `L0` grounding (`l0-plan`), saves `prior_art_refs` to disk, and passes them into worker briefs before any builder edits a file.
2. **Multi-turn chat drift (`request_ledger` + `user_directives`).** Follow-up messages often make agents pivot onto the newest prompt and drop unfinished tasks. Every request and standing rule gets appended to `request_ledger` and `user_directives` in `goal.json` with `P0` to `P2` priority (`backlog-sync`, `check-backlog`), and bug reports reopen affected items automatically.
3. **Artificial caps and slow defaults (`Depth 0..N` uncapped swarms).** Zero caps on models, workers, depth, nodes, `K`, or `L5` shards. Swarms default to `gemini-4-neon` (`xhigh`), reserve `gemini-4-carbon` (`high`) for complex/perfection work, use `gemini-4-hydrogen` (`xhigh`) for simple/fast tasks (`*flash*` banned, `argon` opt-in only), and sync peers via `--peers` and `--collab-dir`.
4. **Deliberation waste on tools and skills (one-pass local-only pairing).** Instead of fetching external packs mid-task or burning turns asking "should I use skill X?", the orchestrator checks locally installed skills and connected MCP servers once at `L0`, pairs exact local paths only on obvious domain matches, and compiles `<450`-token worker briefs so subagents start building right away.
5. **Quitting early or spinning past diminishing returns (calibrated `L5` verification).** Workers debug blockers across peers instead of giving up on the first error. Stopping calibration prefers slight overcook over undercook (mutation checks, clean-room runs, live runtime QA, skeptic probes) while stopping before super-overcook bloat once `0` defects and `< 1%` marginal gain remain (`stop-gate`).

## Install

You only need Python 3.10+ (standard library only, zero pip packages). Clone the repo and run `install.py`:

```bash
git clone https://github.com/lflowers01/zerg-relentless-god-mode.git
cd zerg-relentless-god-mode
python install.py
```

`install.py` copies `zerg` and `relentless-goal` into `~/.agents/skills` and any existing local agent skill directories (Claude, Codex, Gemini, OpenCode, Cursor, and Antigravity). Pass `--target <dir>` if you want to install to a specific path instead.

Run the unit tests with:

```bash
python -I -B -m unittest discover -s skills/zerg/tests -v
python -I -B -m unittest discover -s skills/relentless-goal/tests -v
```

## CLI examples

Every subcommand supports `--json` for structured output.

### Parallel routing, backlog, peer briefs, and swarm checks (`zerg_validate.py`)

```bash
# Plan topology, L0 prior-art grounding, and local-only tool/skill pairing
python skills/zerg/scripts/zerg_validate.py route-plan .gsd/specs/my-feature/route.json --repo . --cook-mode --fast --json
python skills/zerg/scripts/zerg_validate.py l0-plan .gsd/specs/my-feature/l0-plan.json --repo . --json

# Keep multi-turn requests and P0-P2 directives in sync
python skills/zerg/scripts/zerg_validate.py backlog-sync work/goals/my-goal/goal.json --add "REQ-001:Ship core module" --priority P0 --json
python skills/zerg/scripts/zerg_validate.py check-backlog work/goals/my-goal/goal.json --task-graph .gsd/specs/my-feature/task-graph.json --cook-mode --json

# Validate task graphs, peer-connected worker briefs, delegations, tournaments, and wave harvest
python skills/zerg/scripts/zerg_validate.py graph .gsd/specs/my-feature/task-graph.json --cook-mode --min-fanout 3 --strict --json
python skills/zerg/scripts/zerg_validate.py compile-brief --role implementation --spec .gsd/specs/my-feature/task-002.json --peers worker-003 worker-qa --collab-dir scratch/collab -o scratch/brief_002.md
python skills/zerg/scripts/zerg_validate.py delegation .gsd/specs/my-feature/wave1.json --cook-mode --min-fanout 3 --json
python skills/zerg/scripts/zerg_validate.py score-tournament scratch/candidates.json --run-tests --json
python skills/zerg/scripts/zerg_validate.py harvest-wave .gsd/specs/my-feature/wave1-handles.json --brain-root <brainDir> --require-killed --json

# Catch dead modules, active-worker settle bugs, and skill lint errors
python skills/zerg/scripts/zerg_validate.py orphans --root . --src src --entry src/cli/main.py --json
python skills/zerg/scripts/zerg_validate.py check-settle <threadId> --json
python skills/zerg/scripts/zerg_validate.py audit-settled --json
python skills/zerg/scripts/zerg_validate.py skill-lint skills/ --strict-ecosystem --mit-public-stage --json
```

### Goal state, checkpoints, and L5 verification (`cook_audit.py`)

```bash
# Initialize goal state without wiping prior tasks
python skills/relentless-goal/scripts/cook_audit.py init-goal work/goals/my-goal/goal.json --id my-goal --objective "Deliver verified release" --json

# Promote Round 1 atomically, run clean-room + mutation checks, and fuse tournament deltas
python skills/relentless-goal/scripts/cook_audit.py checkpoint-deliverable scratch/staging.md --target deliverable.md --json
python skills/relentless-goal/scripts/cook_audit.py verify-deliverable deliverable.md --seed-dir seed/ --test-cmd "pytest -q" --json
python skills/relentless-goal/scripts/cook_audit.py mutation-check src/ --seed-dir seed/ --test-cmd "pytest -q" --json
python skills/relentless-goal/scripts/cook_audit.py tournament-fuse scratch/cand_a --inspirations scratch/cand_b --test-cmd "pytest -q" --ablate-hunks --json

# Require verified receipts, zero open defects, and calibrated exhaustion before stopping
python skills/relentless-goal/scripts/cook_audit.py stop-gate work/goals/my-goal/goal.json --require-complete --require-cook-mode --require-exhaustion --require-monotonic-scores --json
```

## Credits and license

`zerg` started from early ideas in [rocklambros/zerg](https://github.com/rocklambros/zerg), rebuilt here with AST-based routing, `>= 1%` `L0` prior-art grounding, append-only `request_ledger` tracking, peer-collaborating uncapped swarms, one-pass local tool pairing, and `relentless-goal` verification gates. Released under the [MIT License](LICENSE).
