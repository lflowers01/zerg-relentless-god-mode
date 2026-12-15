# Validator CLI Quick Reference (v3.9)

Run `zerg_validate.py` and `cook_audit.py` (`--json` on all subcommands).

## 1. `zerg_validate.py` (`~/.agents/skills/zerg/scripts/zerg_validate.py`)

| Subcommand | Args & Flags | Purpose |
| --- | --- | --- |
| `route-plan` (`coupling-audit`) | `<spec> [--repo <d>] [--cook-mode] [--strict] [--free-disk-gb <f>] [--min-disk-gb <f>]` | 5-way router; `shared` fallback `<12 GB`. |
| `graph` / `delegation` | `<graph> [--cook-mode] [--min-fanout <n>] [--strict]` / `<wave> [--cook-mode] [--quality-mode] [--max-depth <1..5>] [--free-disk-gb <f>]` | Checks depth `1..5`, disjoint writes, and models. |
| `compile-brief` (`render-brief`) | `[<spec>] [--spec <f>] [--role <r>] [--write <p>...] [--read <p>...] [--verify-cmd <c>] [-o <out>]` | Compiles `<450`-token briefs (`<SUBAGENT-STOP>`). |
| `scout-brief` / `stub-contract` | `<scout> [--max-tokens 600]` / `[<t>] --task-graph <g> --contract-manifest <m> --phase {pre-l2,post-l2} [--root <d>] [--lock-manifest <f>]` | Checks `ScoutBrief` JSON and `L1` stubs. |
| `score-tournament` / `harvest-wave` | `<cands> [--baseline-dir <d>] [--run-tests]` / `<wave> --brain-root <d> [--require-outputs <p>...] [--require-killed] [--recursive-tree]` | Ranks branches; audits `Depth 1..5` reaping. |
| `worktree-plan` / `symbol-contract` | `--repo <d> --feature <s> [--workers <j>] [--fail-on-dirty] [--free-disk-gb <f>]` / `[--target] <p> (--contract <j> \| --baseline <p>)` | Plans worktrees and checks exported symbols. |
| `orphans` | `--root <d> --src <s> [--entry <p>...] [--asset-dirs <d>...] [--require-pbr] [--cook-mode]` | Finds dead code, unwired assets, non-PBR GLBs. |
| `mcp-audit` / `lattice-check` | `<log> [--mcp-root <d>]` (`audit-mcp-transcript`) / `<spec> [--max-depth <n>] [--hard-cap-depth 5] [--max-tree-nodes <n>]` (`recursive-hierarchy`) | Checks MCP reads, `mcp_*`, and write lattices. |
| `check-settle` / `audit-settled` | `<tid>... [--state-db <f>] [--health-json <u>] [--cid <u>] [--shim-tag <t>] [--quiescence-s 5]` / `[<db>] [--state-db <f>] [--health-json <u>]` | Blocks settling live subagents or `tool_call`s. |
| `code-hygiene` / `skill-lint` | `<target> [--include-tests] [--no-fail-on-todo]` / `<dir> [--skill <s>] [--strict-ecosystem] [--mit-public-stage] [--require-openai-yaml]` | Flags silent hazards, frontmatter, and GPL leaks. |

## 2. `cook_audit.py` (`~/.agents/skills/relentless-goal/scripts/cook_audit.py`)

| Subcommand | Args & Flags | Purpose |
| --- | --- | --- |
| `init-goal` / `close-goal` | `<goal> --id <s> --objective <o> [--max-recursion-depth <2..5>]` / `<goal> [--skeptic-cmd <c>...] [--require-monotonic-scores]` | Initializes `cook_mode`; closes `goal.json`. |
| `reconcile-ops` / `stop-gate` | `<goal> [--fix-in-place]` / `<goal> --require-complete --require-cook-mode --require-exhaustion [--require-monotonic-scores] [--require-consecutive-clean-passes <n>]` | Reconciles handles; enforces proven stop criteria. |
| `check-settle` / `audit-settled` | `<tid>... [--state-db <f>] [--health-json <u>] [--cid <u>] [--shim-tag <t>] [--quiescence-s 5]` / `[<db>] [--state-db <f>] [--health-json <u>]` | Receipt-backed SQLite + `/health` settle gate. |
| `checkpoint-deliverable` | `<staging> --target <final> [--immutable-manifest <j>]` | Verifies `>0B` and fences before Round-1 promote. |
| `host-preflight` / `preflight-port` | `<dir> [--min-disk-gb 12.0] [--check-port <p>] [--clean-stale-probes] [--probe-connector]` / `<port> [--host 127.0.0.1] [--fallback-port-range 8766 8799]` | Checks disk/`MAX_PATH`/hooks/temp and TCP ports. |
| `mutation-check` / `verify-l5-probes` / `verify-probe` | `<target> --test-cmd <c> [--seed-dir <d>]` / `<probes> [--baseline-dir <d>]` / `<dir> --probe-cmd <c>` | Checks AST mutation and two-sided `L5` probes. |
| `tournament-fuse` / `diff-discriminate` / `blind-drafts` | `<primary> --inspirations <d>... --test-cmd <c> [--ablate-hunks]` / `<c>... --target-module <m>` / `<drafts>... -o <out>` | Grafts ablated AST hunks or blinds drafts. |
| `recite-state` / `log-decision` | `<goal> [--max-tokens 100]` / `<dir> --phase <p> --decision <d> --rationale <r> --evidence-path <e> --outcome <o>` | Emits `<=100`-token state and TSV decision rows. |
| `verify-deliverable` / `fixture-integrity` | `<md> [--seed-dir <d>] [--test-cmd <c>] [--single-file-name <f>]` / `<file> [--min-lines 200]` | Clean-room extracts blocks and checks fixtures. |
| `render-table` / `check-table-parity` | `<json> -o <table.md>` / `<md> <json>` | Renders tables and checks `0.0%` metric parity. |
| `verify-notebook-claims` / `check-benchmark` | `<script.py> <json> [--deliverable <md>]` / `<bench.json> [--min-trials 5]` | Checks metric provenance and `>= 5` A/B trials. |
| `check-visual-dom` / `check-contrast` | `<target> [--min-mean-y 20] [--min-p95-y 15]` / `<target> [--min-ratio 4.5]` | Audits DOM/SVG layout, PNG luma, WCAG contrast. |
| `check-formal-proof` / `check-ml-quant` | `<target> [--build-cmd <c>]` / `<target> [--metrics-json <j>] [--require-friction]` | Blocks `sorry`/`axiom` vacuity and ML leakage. |
| `check-spatial-3d` / `check-uv-pdf` | `<target> [--render-sheet <png>...]` / `[--texture <png>...] [--contact-sheet <png>] [--page-png <png>...]` | Detects 3D Z-fighting and UV/PDF margin bleed. |
| `check-keybindings` / `check-anchors` | `<root> [--src-dir <d>...] [--asset-dir <d>...]` (`check-assets`) / `<spec> <repo> [--require-anchors]` | Flags keybind clashes and checks SHA anchors. |
| `check-payload` / `check-patch-id` / `check-marker-comments` | `<path> [--max-chunk-bytes 12288] [--max-turn-write-bytes 18432]` / `<a> <b>` / `<before> <after>` | Guards chunk/turn bytes, key order, and markers. |
| `code-hygiene` / `check-encoding` / `check-prose` / `check-banner` / `check-command` | `<t> [--include-tests]` (`silent-hazard`) / `<t> [--check-empty-turn]` / `<t> [--forbid <w>...]` / `<reply>` / `<cmd>` | Blocks hazards, control bytes, slop, and `sleep`. |
