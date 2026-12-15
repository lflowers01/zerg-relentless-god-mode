# Validator CLI Quick Reference (v3.8)

Run `zerg_validate.py` and `cook_audit.py` (`--json` on all subcommands).

## 1. `zerg_validate.py` (`~/.agents/skills/zerg/scripts/zerg_validate.py`)

| Subcommand | Args & Flags | Purpose |
| --- | --- | --- |
| `route-plan` (`coupling-audit`) | `<spec> [--repo <d>] [--cook-mode] [--strict] [--free-disk-gb <f>] [--min-disk-gb <f>]` | 5-way topology router; `shared` fallback `<12 GB`. |
| `graph` / `delegation` | `<graph> [--cook-mode] [--min-fanout <n>] [--strict]` / `<wave> [--cook-mode] [--quality-mode] [--max-depth <1..5>] [--free-disk-gb <f>]` | Checks topologies, depth `1..5`, disjoint writes, and non-Flash models. |
| `compile-brief` (`render-brief`) | `[<spec>] [--spec <f>] [--role <r>] [--write <p>...] [--read <p>...] [--verify-cmd <c>] [-o <out>]` | Compiles `<450`-token 3-zone briefs with `<SUBAGENT-STOP>`. |
| `scout-brief` / `stub-contract` | `<scout> [--max-tokens 600]` / `[<t>] --task-graph <g> --contract-manifest <m> --phase {pre-l2,post-l2} [--root <d>] [--lock-manifest <f>]` | Checks `<600`-token `ScoutBrief` JSON and `L1` interface stubs. |
| `score-tournament` / `harvest-wave` | `<cands> [--baseline-dir <d>] [--run-tests]` / `<wave> --brain-root <d> [--require-outputs <p>...] [--require-killed] [--recursive-tree]` | Ranks `K = 3..5` branches; audits `Depth 1..5` transcripts and reaping. |
| `worktree-plan` / `symbol-contract` | `--repo <d> --feature <s> [--workers <j>] [--fail-on-dirty] [--free-disk-gb <f>]` / `[--target] <p> (--contract <j> \| --baseline <p>)` | Blocks dirty collisions, plans worktrees, and checks exported symbols. |
| `orphans` | `--root <d> --src <s> [--entry <p>...] [--asset-dirs <d>...] [--require-pbr] [--cook-mode]` | Finds dead modules, import islands, unwired assets, and non-PBR GLBs. |
| `mcp-audit` / `lattice-check` | `<log> [--mcp-root <d>]` (`audit-mcp-transcript`) / `<spec> [--max-depth <n>] [--hard-cap-depth 5] [--max-tree-nodes <n>]` (`recursive-hierarchy`) | Checks MCP schema reads before calls and write-subset lattices. |
| `code-hygiene` / `skill-lint` | `<target> [--include-tests] [--no-fail-on-todo]` / `<dir> [--strict-ecosystem] [--mit-public-stage] [--require-openai-yaml]` | Flags silent Python hazards, frontmatter/`openai.yaml` bugs, and GPL leaks. |

## 2. `cook_audit.py` (`~/.agents/skills/relentless-goal/scripts/cook_audit.py`)

| Subcommand | Args & Flags | Purpose |
| --- | --- | --- |
| `init-goal` / `close-goal` | `<goal> --id <s> --objective <o> [--max-recursion-depth <2..5>]` / `<goal> [--skeptic-cmd <c>...] [--require-monotonic-scores]` | Initializes sticky `cook_mode` and closes `goal.json` with receipts. |
| `reconcile-ops` / `stop-gate` | `<goal> [--fix-in-place]` / `<goal> --require-complete --require-cook-mode --require-exhaustion [--require-monotonic-scores] [--require-consecutive-clean-passes <n>]` | Reconciles handles; enforces proven criteria, non-Flash `L5`, and monotonic scores. |
| `checkpoint-deliverable` | `<staging> --target <final> [--immutable-manifest <j>]` | Verifies `>0B`, fences, and syntax before promoting Round 1. |
| `host-preflight` / `preflight-port` | `<dir> [--min-disk-gb 12.0] [--check-port <p>]` / `<port> [--host 127.0.0.1] [--fallback-port-range 8766 8799]` | Checks disk/`MAX_PATH`/`pstack` hooks and probes TCP ports `<100ms`. |
| `mutation-check` / `verify-l5-probes` / `verify-probe` | `<target> --test-cmd <c> [--seed-dir <d>]` / `<probes> [--baseline-dir <d>]` / `<dir> --probe-cmd <c>` | Checks two-sided AST mutation and `L5` probes (`0` base, `!= 0` mutant). |
| `tournament-fuse` / `diff-discriminate` / `blind-drafts` | `<primary> --inspirations <d>... --test-cmd <c> [--ablate-hunks]` / `<c>... --target-module <m>` / `<drafts>... -o <out>` | Grafts ablated AST delta hunks or anonymizes studio drafts. |
| `recite-state` / `log-decision` | `<goal> [--max-tokens 100]` / `<dir> --phase <p> --decision <d> --rationale <r> --evidence-path <e> --outcome <o>` | Emits `<=100`-token summaries and appends TSV decision rows. |
| `verify-deliverable` / `fixture-integrity` | `<md> [--seed-dir <d>] [--test-cmd <c>] [--single-file-name <f>]` / `<file> [--min-lines 200]` | Clean-room extracts polyglot blocks (`python -I -B`) and checks fixtures. |
| `render-table` / `check-table-parity` | `<json> -o <table.md>` / `<md> <json>` | Renders 1-number-per-cell tables and checks `0.0%` numeric/`<`/`>` parity. |
| `verify-notebook-claims` / `check-benchmark` | `<script.py> <json> [--deliverable <md>]` / `<bench.json> [--min-trials 5]` | Checks metric provenance + OAT sweeps and `>= 5` interleaved A/B trials. |
| `check-visual-dom` / `check-contrast` | `<target> [--min-mean-y 20] [--min-p95-y 15]` / `<target> [--min-ratio 4.5]` | Audits DOM/SVG layout + PNG Rec. 709 black-crush and WCAG contrast. |
| `check-formal-proof` / `check-ml-quant` | `<target> [--build-cmd <c>]` / `<target> [--metrics-json <j>] [--require-friction]` | Blocks `sorry`/`admit`/`axiom` or TLA+ vacuity, and ML leakage/friction. |
| `check-spatial-3d` / `check-uv-pdf` | `<target> [--render-sheet <png>...]` / `[--texture <png>...] [--contact-sheet <png>] [--page-png <png>...]` | Detects 3D Z-fighting/unanchored parts and UV/PDF margin bleed. |
| `check-keybindings` / `check-anchors` | `<root> [--src-dir <d>...] [--asset-dir <d>...]` (`check-assets`) / `<spec> <repo> [--require-anchors]` | Flags keybind clashes/unwired assets and checks `Source read at <sha>` anchors. |
| `check-payload` / `check-patch-id` / `check-marker-comments` | `<path> [--max-chunk-bytes 12288] [--max-turn-write-bytes 18432]` / `<a> <b>` / `<before> <after>` | Guards chunk/turn bytes + `"Path"` order, patch-id parity, and markers. |
| `code-hygiene` / `check-encoding` / `check-prose` / `check-banner` / `check-command` | `<t> [--include-tests]` (`silent-hazard`) / `<t> [--check-empty-turn]` / `<t> [--forbid <w>...]` / `<reply>` / `<cmd>` | Blocks silent hazards, control bytes, AI-slop/em-dashes, banners, and `sleep`. |
