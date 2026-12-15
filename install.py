#!/usr/bin/env python3
"""Install zerg and relentless-goal skills into ~/.agents/skills plus existing local agent skill directories."""

import argparse
import pathlib
import shutil


def main() -> None:
    ap = argparse.ArgumentParser(description="Install zerg + relentless-goal skills.")
    ap.add_argument(
        "--target",
        action="append",
        default=[],
        help="Skill directory target (defaults to ~/.agents/skills and existing local harness skill roots).",
    )
    args = ap.parse_args()

    repo_skills = pathlib.Path(__file__).resolve().parent / "skills"
    home = pathlib.Path.home()
    targets = [pathlib.Path(t).expanduser() for t in args.target]
    if not targets:
        targets = [home / ".agents" / "skills"]
        candidates = [
            home / ".claude" / "skills",
            home / ".codex" / "skills",
            home / ".gemini" / "config" / "skills",
            home / ".opencode" / "skills",
            home / ".config" / "opencode" / "skills",
            home / ".cursor" / "skills",
        ]
        agy_providers = home / ".t3" / "userdata" / "providers" / "antigravity"
        if agy_providers.exists():
            candidates.extend(sorted(agy_providers.glob("*/config/skills")))
        for extra in candidates:
            if extra.exists():
                targets.append(extra)

    for root in targets:
        root.mkdir(parents=True, exist_ok=True)
        for name in ("zerg", "relentless-goal"):
            src = repo_skills / name
            dst = root / name
            if dst.exists():
                for child in list(dst.iterdir()):
                    if child.name == ".git":
                        continue
                    if child.is_dir():
                        shutil.rmtree(child)
                    else:
                        child.unlink()
            else:
                dst.mkdir(parents=True, exist_ok=True)
            shutil.copytree(
                src,
                dst,
                dirs_exist_ok=True,
                ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc", ".pytest_cache"),
            )
            print(f"Installed {name} -> {dst}")


if __name__ == "__main__":
    main()
