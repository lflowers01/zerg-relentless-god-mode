# Validator CLI Quick Reference (v3.10)

Run `zerg_validate.py` and `cook_audit.py` (`--json` on all subcommands).

## 1. `zerg_validate.py` (`~/.agents/skills/zerg/scripts/zerg_validate.py`)

| Subcommand | Args & Flags | Purpose |
| --- | --- | --- |
| `route-plan` (`coupling-audit`) | `<spec> [--repo] [--cook-mode] [--strict] [--free-disk-gb] [--min-disk-gb] [--backlog]` | 5-way router; `<12 GB` shared. |
| `l0-plan` | `[<plan>] [--repo] [--skills-dir] [--mcp-dir] [--task]` | `>=1%` `L0` & local tools. |
| `graph` / `delegation` | `<graph> [--cook-mode] [--min-fanout] [--strict] [--backlog]` / `<wave> [--cook-mode] [--quality-mode] [--max-depth] [--free-disk-gb] [--backlog]` | Depth `1..N`, writes, backlog. |
| `backlog-sync` (`sync-backlog`) / `check-backlog` | `<goal> [--add] [--priority] [--directive] [--reopen] [--prove] [--cancel] [--cancel-evidence] [--evidence] [--depends-on] [--requires-runtime] [--runtime-verified] [--l5-verified] [--turn] [--baseline-goal]` / `<goal> [--baseline-goal] [--task-graph] [--wave] [--require-complete] [--require-verification-lane] [--require-runtime-verification] [--check-evidence-paths] [--cook-mode]` | Ledger & anti-pivot. |
| `compile-brief` (`render-brief`) | `[<spec>] [--spec] [--role] [--write] [--read] [--peers] [--collab-dir] [-o <out>]` | `<450`-tok `<SUBAGENT-STOP>` briefs. |
| `scout-brief` / `stub-contract` | `<scout> [--max-tokens 600]` / `[<t>] --task-graph <g> --contract-manifest <m> --phase {pre-l2,post-l2} [--root] [--lock-manifest]` | `ScoutBrief` & `L1` stubs. |
| `score-tournament` / `harvest-wave` | `<cands> [--baseline-dir] [--run-tests]` / `<wave> --brain-root [--require-outputs] [--require-killed] [--recursive-tree]` | Ranks branches; `D1..N` reap. |
| `worktree-plan` / `symbol-contract` | `--repo --feature [--workers] [--fail-on-dirty] [--free-disk-gb]` / `[--target] <p> (--contract \| --baseline)` | Worktrees; symbols. |
| `orphans` | `--root --src [--entry] [--asset-dirs] [--require-pbr] [--cook-mode]` | Dead code, assets, PBR. |
| `mcp-audit` / `lattice-check` | `<log> [--mcp-root]` (`audit-mcp-transcript`) / `<spec> [--max-depth] [--hard-cap-depth] [--max-tree-nodes]` (`recursive-hierarchy`) | MCP reads; `D0..N` lattices. |
| `check-settle` / `audit-settled` | `<tid>... [--state-db] [--health-json] [--cid] [--shim-tag] [--quiescence-s 5]` / `[<db>] [--state-db] [--health-json]` | Blocks live settle. |
| `code-hygiene` / `skill-lint` | `<target> [--include-tests] [--no-fail-on-todo]` / `<dir> [--skill] [--strict-ecosystem] [--mit-public-stage] [--require-openai-yaml]` | Hazards, lint, GPL. |

## 2. `cook_audit.py` (`~/.agents/skills/relentless-goal/scripts/cook_audit.py`)

| Subcommand | Args & Flags | Purpose |
| --- | --- | --- |
| `init-goal` / `close-goal` | `<goal> --id --objective [--max-recursion-depth] [--allow-reset]` / `<goal> [--skeptic-cmd] [--require-monotonic-scores]` | Merge init; close goal. |
| `l0-plan` | `<goal> [--refs] [--query] [--required] [--no-research-rationale]` | `L0` `prior_art_refs` gate. |
| `backlog-sync` (`sync-backlog`) / `check-backlog` | `<goal> [--add] [--priority] [--directive] [--reopen] [--prove] [--cancel] [--evidence] [--runtime-verified] [--l5-verified]` / `<goal> [--baseline-goal] [--task-graph] [--wave] [--require-complete] [--cook-mode]` | Ledger & waves. |
| `reconcile-ops` / `stop-gate` | `<goal> [--fix-in-place]` / `<goal> --require-complete --require-cook-mode --require-exhaustion [--require-monotonic-scores] [--require-consecutive-clean-passes]` | Ops handles; stop gate. |
| `check-settle` / `audit-settled` | `<tid>... [--state-db] [--health-json] [--quiescence-s 5]` / `[<db>] [--state-db]` | SQLite + `/health` settle. |
| `checkpoint-deliverable` | `<staging> --target <final> [--immutable-manifest]` | `>0B` & fences for R1. |
| `host-preflight` / `preflight-port` | `<dir> [--min-disk-gb] [--check-port] [--clean-stale-probes] [--probe-connector]` / `<port> [--host] [--fallback-port-range]` | Disk/`MAX_PATH` & ports. |
| `mutation-check` / `verify-l5-probes` / `verify-probe` | `<target> --test-cmd [--seed-dir]` / `<probes> [--baseline-dir]` / `<dir> --probe-cmd` | AST mutation & `L5` probes. |
| `tournament-fuse` / `diff-discriminate` / `blind-drafts` | `<primary> --inspirations --test-cmd [--ablate-hunks]` / `<c>... --target-module` / `<drafts>... -o` | `>=1` AST fuse; drafts. |
| `recite-state` / `log-decision` | `<goal> [--max-tokens]` / `<dir> --phase --decision --rationale --evidence-path --outcome` | `<=100`-tok state; TSV. |
| `verify-deliverable` / `fixture-integrity` | `<md> [--seed-dir] [--test-cmd] [--single-file-name]` / `<file> [--min-lines]` | Clean-room; fixtures. |
| `render-table` / `check-table-parity` | `<json> -o <table.md>` / `<md> <json>` | Tables & `0.0%` parity. |
| `verify-notebook-claims` / `check-benchmark` | `<script.py> <json> [--deliverable]` / `<bench.json> [--min-trials]` | Provenance & `>=5` trials. |
| `check-visual-dom` / `check-contrast` | `<target> [--min-mean-y] [--min-p95-y]` / `<target> [--min-ratio]` | DOM/SVG, luma, WCAG. |
| `check-formal-proof` / `check-ml-quant` | `<target> [--build-cmd]` / `<target> [--metrics-json] [--require-friction]` | `sorry`/`axiom`; ML leak. |
| `check-spatial-3d` / `check-uv-pdf` | `<target> [--render-sheet]` / `[--texture] [--contact-sheet] [--page-png]` | 3D Z-fight; UV/PDF. |
| `check-keybindings` / `check-anchors` | `<root> [--src-dir] [--asset-dir]` (`check-assets`) / `<spec> <repo> [--require-anchors]` | Keybinds & SHA anchors. |
| `check-payload` / `check-patch-id` / `check-marker-comments` | `<path> [--max-chunk-bytes] [--max-turn-write-bytes]` / `<a> <b>` / `<before> <after>` | Chunk bytes, order. |
| `code-hygiene` / `check-encoding` / `check-prose` / `check-banner` / `check-command` | `<t> [--include-tests]` (`silent-hazard`) / `<t> [--check-empty-turn]` / `<t> [--forbid]` / `<reply>` / `<cmd>` | Hazards, slop, `sleep`. |
