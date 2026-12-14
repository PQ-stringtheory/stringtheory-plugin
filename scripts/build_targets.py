#!/usr/bin/env python3
"""Build and validate per-platform release targets for StringTheory Plugin.

Single-source-of-truth builder: edits to shared `skills/`, `rules/` (or `GEMINI.md`),
`assets/logo.png`, `README.md`, `LICENSE`, and manifests on `main` compile cleanly into
three isolated, zero-warning platform targets:

  - `claude`      -> `release/claude`      (0 images/fonts, clean `.claude-plugin/plugin.json`)
  - `antigravity` -> `release/antigravity` (`agy plugin validate --strict` EXIT=0, `rules/AGENTS.md`)
  - `codex`       -> `release/codex`       (clean `.codex-plugin/plugin.json`, no Cursor files)

Usage:
  python3 scripts/build_targets.py --version 2.0.0 --zip --require-agy
  python3 scripts/build_targets.py --version 2.0.0 --update-branches --require-agy
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ALL_TARGETS = ("claude", "antigravity", "codex")

FORBIDDEN_IMAGE_FONT_EXTS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".svg",
    ".ico",
    ".ttf",
    ".otf",
    ".woff",
    ".woff2",
}

SKIP_NAMES = {".DS_Store", "Thumbs.db"}


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def copy_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def copy_tree_clean(src: Path, dst: Path) -> None:
    for root, dirs, files in os.walk(src):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_NAMES and not d.startswith(".git"))
        rel_root = Path(root).relative_to(src)
        for fname in sorted(files):
            if fname in SKIP_NAMES:
                continue
            copy_file(Path(root) / fname, dst / rel_root / fname)


def build_claude(repo: Path, out: Path, version: str) -> None:
    plugin = load_json(repo / ".claude-plugin" / "plugin.json")
    plugin["version"] = version
    # Anthropic's directory reads the listing icon from the portal UI upload and
    # auto-refuses new binary images in the scanned git repository.
    plugin.pop("icon", None)
    write_json(out / ".claude-plugin" / "plugin.json", plugin)

    marketplace_src = repo / ".claude-plugin" / "marketplace.json"
    if marketplace_src.exists():
        marketplace = load_json(marketplace_src)
        for entry in marketplace.get("plugins", []):
            entry["version"] = version
            entry["source"] = "./"
        write_json(out / ".claude-plugin" / "marketplace.json", marketplace)

    copy_file(repo / ".mcp.json", out / ".mcp.json")
    copy_tree_clean(repo / "skills", out / "skills")
    copy_file(repo / "README.md", out / "README.md")
    copy_file(repo / "LICENSE", out / "LICENSE")


def build_antigravity(repo: Path, out: Path, version: str) -> None:
    plugin = load_json(repo / ".antigravity-plugin" / "plugin.json")
    plugin["version"] = version
    write_json(out / ".antigravity-plugin" / "plugin.json", plugin)

    copy_file(repo / "mcp_config.json", out / "mcp_config.json")
    copy_file(repo / "assets" / "logo.png", out / "assets" / "logo.png")
    copy_tree_clean(repo / "skills", out / "skills")

    # Antigravity loads plugin rules strictly from `rules/` (plain markdown).
    rules_dir = repo / "rules"
    if rules_dir.is_dir() and any(rules_dir.glob("*.md")):
        copy_tree_clean(rules_dir, out / "rules")
    else:
        copy_file(repo / "GEMINI.md", out / "rules" / "AGENTS.md")

    copy_file(repo / "README.md", out / "README.md")
    copy_file(repo / "LICENSE", out / "LICENSE")


def build_codex(repo: Path, out: Path, version: str) -> None:
    plugin = load_json(repo / ".codex-plugin" / "plugin.json")
    plugin["version"] = version
    write_json(out / ".codex-plugin" / "plugin.json", plugin)

    copy_file(repo / ".mcp.json", out / ".mcp.json")
    copy_file(repo / "assets" / "logo.png", out / "assets" / "logo.png")
    copy_tree_clean(repo / "skills", out / "skills")
    copy_file(repo / "README.md", out / "README.md")
    copy_file(repo / "LICENSE", out / "LICENSE")


def validate_claude(out: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = out / ".claude-plugin" / "plugin.json"
    if not manifest_path.exists():
        return ["missing .claude-plugin/plugin.json"]
    manifest = load_json(manifest_path)
    if "icon" in manifest:
        errors.append(".claude-plugin/plugin.json must not contain 'icon' (portal-managed)")
    for path in out.rglob("*"):
        if path.is_file() and path.suffix.lower() in FORBIDDEN_IMAGE_FONT_EXTS:
            errors.append(f"forbidden image/font file in claude target: {path.relative_to(out)}")
    for forbidden in (
        ".antigravity-plugin",
        ".codex-plugin",
        ".cursor-plugin",
        "mcp_config.json",
        "mcp.json",
        "plugin.json",
        "GEMINI.md",
        "gemini-extension.json",
        "assets",
    ):
        if (out / forbidden).exists():
            errors.append(f"unexpected non-claude artifact: {forbidden}")
    if not list((out / "skills").glob("*/SKILL.md")):
        errors.append("no skills/*/SKILL.md found")
    return errors


def validate_antigravity(out: Path, require_agy: bool) -> list[str]:
    errors: list[str] = []
    manifest_path = out / ".antigravity-plugin" / "plugin.json"
    if not manifest_path.exists():
        return ["missing .antigravity-plugin/plugin.json"]
    manifest = load_json(manifest_path)
    logo = manifest.get("logo")
    if not logo or not (out / logo).is_file():
        errors.append(f"missing logo referenced in manifest: {logo}")
    if not list((out / "rules").glob("*.md")):
        errors.append("missing rules/*.md for Antigravity")
    if not list((out / "skills").glob("*/SKILL.md")):
        errors.append("no skills/*/SKILL.md found")
    for forbidden in (
        ".mcp.json",
        "mcp.json",
        "plugin.json",
        "GEMINI.md",
        "gemini-extension.json",
        ".claude-plugin",
        ".codex-plugin",
        ".cursor-plugin",
    ):
        if (out / forbidden).exists():
            errors.append(f"unexpected non-antigravity artifact: {forbidden}")

    agy_bin = shutil.which("agy")
    if agy_bin:
        proc = subprocess.run(
            [agy_bin, "plugin", "validate", str(out), "--strict"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(
                f"agy plugin validate --strict failed (exit {proc.returncode}):\n"
                f"{proc.stdout}{proc.stderr}".strip()
            )
    elif require_agy:
        errors.append("agy CLI not found on PATH (--require-agy set)")
    return errors


def validate_codex(out: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = out / ".codex-plugin" / "plugin.json"
    if not manifest_path.exists():
        return ["missing .codex-plugin/plugin.json"]
    manifest = load_json(manifest_path)
    interface = manifest.get("interface", {})
    for key in ("logo", "composerIcon"):
        rel = interface.get(key)
        if rel and not (out / rel).is_file():
            errors.append(f"missing interface.{key}: {rel}")
    for forbidden in (".cursor-plugin", "mcp.json", ".claude-plugin", ".antigravity-plugin", "GEMINI.md"):
        if (out / forbidden).exists():
            errors.append(f"unexpected non-codex artifact: {forbidden}")
    if not list((out / "skills").glob("*/SKILL.md")):
        errors.append("no skills/*/SKILL.md found")
    return errors


def make_zip(src_dir: Path, zip_path: Path) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(src_dir.rglob("*")):
            if path.is_file():
                zf.write(path, path.relative_to(src_dir).as_posix())


def git_run(repo: Path, args: list[str], env: dict[str, str] | None = None, input_text: str | None = None) -> str:
    proc = subprocess.run(
        ["git", *args],
        cwd=repo,
        env=env,
        input=input_text,
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout.strip()


def update_release_branch(repo: Path, target: str, target_dir: Path, version: str, source_sha: str) -> str:
    branch = f"release/{target}"
    ref = f"refs/heads/{branch}"

    parent_sha: str | None = None
    for candidate in (ref, f"refs/remotes/origin/{branch}"):
        res = subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", candidate],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            parent_sha = res.stdout.strip()
            break

    with tempfile.TemporaryDirectory() as tmpdir:
        index_file = str(Path(tmpdir) / "index")
        env = os.environ.copy()
        env["GIT_INDEX_FILE"] = index_file
        env["GIT_WORK_TREE"] = str(target_dir.resolve())

        git_run(repo, ["add", "--all"], env=env)
        tree_sha = git_run(repo, ["write-tree"], env=env)

        if parent_sha:
            parent_tree = git_run(repo, ["rev-parse", f"{parent_sha}^{{tree}}"])
            if parent_tree == tree_sha:
                git_run(repo, ["update-ref", ref, parent_sha])
                print(f"[{target}] branch {branch} already up to date at {parent_sha[:10]}")
                return parent_sha

        commit_msg = (
            f"release({target}): v{version} from {source_sha[:10]}\n\n"
            f"Generated cleanly by scripts/build_targets.py.\n"
        )
        cmd = ["commit-tree", tree_sha]
        if parent_sha:
            cmd.extend(["-p", parent_sha])
        commit_sha = git_run(repo, cmd, input_text=commit_msg)
        git_run(repo, ["update-ref", ref, commit_sha])
        print(f"[{target}] updated {branch} -> {commit_sha[:10]} (tree {tree_sha[:10]})")
        return commit_sha


def main() -> int:
    parser = argparse.ArgumentParser(description="Build & validate StringTheory plugin release targets.")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--out-dir", type=Path, default=None)
    parser.add_argument("--version", type=str, default=None, help="Target semver version (defaults to .antigravity-plugin/plugin.json)")
    parser.add_argument("--targets", type=str, default=",".join(ALL_TARGETS), help="Comma-separated targets: claude,antigravity,codex")
    parser.add_argument("--zip", action="store_true", help="Write dist/zips/stringtheory-<target>-v<version>.zip archives")
    parser.add_argument("--require-agy", action="store_true", help="Fail if agy CLI is unavailable")
    parser.add_argument("--update-branches", action="store_true", help="Commit generated trees to local release/<target> branches")
    args = parser.parse_args()

    repo = args.repo.resolve()
    out_dir = (args.out_dir or (repo / "dist" / "targets")).resolve()
    version = args.version or load_json(repo / ".antigravity-plugin" / "plugin.json")["version"]
    targets = [t.strip() for t in args.targets.split(",") if t.strip()]
    unknown = [t for t in targets if t not in ALL_TARGETS]
    if unknown:
        print(f"ERROR: unknown target(s): {', '.join(unknown)}", file=sys.stderr)
        return 2

    source_sha = git_run(repo, ["rev-parse", "HEAD"])

    builders = {
        "claude": build_claude,
        "antigravity": build_antigravity,
        "codex": build_codex,
    }
    validators = {
        "claude": lambda p: validate_claude(p),
        "antigravity": lambda p: validate_antigravity(p, args.require_agy),
        "codex": lambda p: validate_codex(p),
    }

    all_ok = True
    for target in targets:
        target_dir = out_dir / target
        if target_dir.exists():
            shutil.rmtree(target_dir)
        target_dir.mkdir(parents=True, exist_ok=True)

        builders[target](repo, target_dir, version)
        errors = validators[target](target_dir)
        if errors:
            all_ok = False
            print(f"[{target}] FAILED validation:", file=sys.stderr)
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
            continue

        file_count = sum(1 for p in target_dir.rglob("*") if p.is_file())
        print(f"[{target}] PASSED validation ({file_count} files, v{version}) -> {target_dir}")

        if args.zip:
            zip_path = repo / "dist" / "zips" / f"stringtheory-{target}-v{version}.zip"
            make_zip(target_dir, zip_path)
            print(f"[{target}] wrote {zip_path}")

        if args.update_branches:
            update_release_branch(repo, target, target_dir, version, source_sha)

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
