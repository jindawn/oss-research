#!/usr/bin/env python3
"""Collect deterministic, read-only metadata from a local Git repository.

This helper never accesses the network and never executes target-project code.
Its output is evidence input, not an automatic project-health score.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlsplit, urlunsplit


MAX_ANALYZED_FILES = 50_000
COMMAND_TIMEOUT_SECONDS = 30
LICENSE_NAMES = {"license", "licence", "copying", "notice", "copyright"}
MANIFEST_NAMES = {
    "package.json",
    "deno.json",
    "deno.jsonc",
    "bun.lockb",
    "pyproject.toml",
    "setup.py",
    "setup.cfg",
    "requirements.txt",
    "pipfile",
    "poetry.lock",
    "uv.lock",
    "cargo.toml",
    "cargo.lock",
    "go.mod",
    "go.sum",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "gradle.properties",
    "composer.json",
    "gemfile",
    "mix.exs",
    "pubspec.yaml",
    "build.sbt",
    "cmakelists.txt",
    "makefile",
}
LANGUAGE_BY_EXTENSION = {
    ".py": "Python",
    ".js": "JavaScript",
    ".mjs": "JavaScript",
    ".cjs": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".go": "Go",
    ".rs": "Rust",
    ".java": "Java",
    ".kt": "Kotlin",
    ".kts": "Kotlin",
    ".rb": "Ruby",
    ".php": "PHP",
    ".cs": "C#",
    ".c": "C",
    ".h": "C/C++ headers",
    ".cc": "C++",
    ".cpp": "C++",
    ".cxx": "C++",
    ".swift": "Swift",
    ".scala": "Scala",
    ".ex": "Elixir",
    ".exs": "Elixir",
    ".erl": "Erlang",
    ".fs": "F#",
    ".fsx": "F#",
    ".dart": "Dart",
    ".lua": "Lua",
    ".r": "R",
    ".sh": "Shell",
    ".bash": "Shell",
    ".zsh": "Shell",
    ".ps1": "PowerShell",
    ".sql": "SQL",
    ".vue": "Vue",
    ".svelte": "Svelte",
}


class GitError(RuntimeError):
    """Raised when a required Git command cannot be completed."""


def run_git(
    repo: Path, args: Iterable[str], *, check: bool = True, timeout: int = COMMAND_TIMEOUT_SECONDS
) -> str:
    command = [
        "git",
        "-c",
        "core.fsmonitor=false",
        "-c",
        "core.hooksPath=",
        "-C",
        str(repo),
        *args,
    ]
    env = os.environ.copy()
    env.update({"LC_ALL": "C", "LANG": "C", "GIT_OPTIONAL_LOCKS": "0"})
    try:
        completed = subprocess.run(
            command,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=env,
        )
    except FileNotFoundError as exc:
        raise GitError("git executable was not found") from exc
    except subprocess.TimeoutExpired as exc:
        raise GitError(f"git command timed out after {timeout}s: {' '.join(args)}") from exc
    if check and completed.returncode != 0:
        detail = completed.stderr.strip().splitlines()
        message = detail[-1] if detail else f"exit status {completed.returncode}"
        raise GitError(f"git {' '.join(args)} failed: {message}")
    return completed.stdout


def optional_git(repo: Path, args: Iterable[str]) -> str | None:
    try:
        value = run_git(repo, args, check=True).strip()
    except GitError:
        return None
    return value or None


def redact_remote(remote: str) -> str:
    """Redact userinfo and URL components commonly used to carry access tokens."""

    scp_match = re.match(r"^(?P<user>[^@/\s]+)@(?P<host>[^:/\s]+):(?P<path>.+)$", remote)
    if scp_match:
        user = scp_match.group("user")
        safe_user = user if user.lower() in {"git", "hg"} else "<redacted-user>"
        return f"{safe_user}@{scp_match.group('host')}:{scp_match.group('path')}"

    try:
        parsed = urlsplit(remote)
    except ValueError:
        return "<redacted-invalid-url>"
    if parsed.scheme in {"http", "https"} and parsed.hostname:
        host = parsed.hostname
        if parsed.port:
            host = f"{host}:{parsed.port}"
        return urlunsplit((parsed.scheme, host, parsed.path, "", ""))
    if parsed.scheme == "ssh" and parsed.hostname:
        host = parsed.hostname
        if parsed.port:
            host = f"{host}:{parsed.port}"
        user = parsed.username or "git"
        safe_user = user if user.lower() in {"git", "hg"} else "<redacted-user>"
        return urlunsplit((parsed.scheme, f"{safe_user}@{host}", parsed.path, "", ""))
    return remote


def parse_remotes(repo: Path) -> list[dict[str, str]]:
    raw = optional_git(repo, ["remote", "-v"])
    if not raw:
        return []
    remotes: list[dict[str, str]] = []
    seen: set[tuple[str, str, str]] = set()
    pattern = re.compile(r"^(?P<name>\S+)\s+(?P<url>.+?)\s+\((?P<kind>fetch|push)\)$")
    for line in raw.splitlines():
        match = pattern.match(line)
        if not match:
            continue
        item = (
            match.group("name"),
            match.group("kind"),
            redact_remote(match.group("url")),
        )
        if item in seen:
            continue
        seen.add(item)
        remotes.append({"name": item[0], "kind": item[1], "url": item[2]})
    return remotes


def parse_shortlog(raw: str | None) -> list[dict[str, Any]]:
    contributors: list[dict[str, Any]] = []
    for line in (raw or "").splitlines():
        match = re.match(r"^\s*(\d+)\s+(.+?)\s*$", line)
        if match:
            contributors.append({"name": match.group(2), "commits": int(match.group(1))})
    return contributors


def contributor_summary(repo: Path, has_head: bool) -> dict[str, Any]:
    if not has_head:
        return {
            "all_time_count": 0,
            "recent_365_day_count": 0,
            "top_all_time": [],
            "top_1_commit_share": None,
            "top_3_commit_share": None,
        }
    all_time = parse_shortlog(optional_git(repo, ["shortlog", "-s", "-n", "HEAD"]))
    recent = parse_shortlog(
        optional_git(repo, ["shortlog", "-s", "-n", "--since=365.days", "HEAD"])
    )
    total = sum(item["commits"] for item in all_time)

    def share(count: int) -> float | None:
        if not total:
            return None
        return round(sum(item["commits"] for item in all_time[:count]) / total, 4)

    return {
        "all_time_count": len(all_time),
        "recent_365_day_count": len(recent),
        "top_all_time": all_time[:10],
        "top_1_commit_share": share(1),
        "top_3_commit_share": share(3),
    }


def count_commits(repo: Path, since: str | None = None) -> int | None:
    args = ["rev-list", "--count"]
    if since:
        args.append(f"--since={since}")
    args.append("HEAD")
    raw = optional_git(repo, args)
    return int(raw) if raw and raw.isdigit() else None


def latest_commit(repo: Path) -> dict[str, Any] | None:
    raw = optional_git(repo, ["log", "-1", "--format=%H%x00%aI%x00%an%x00%s", "HEAD"])
    if not raw:
        return None
    parts = raw.split("\x00", 3)
    if len(parts) != 4:
        return None
    return {"sha": parts[0], "authored_at": parts[1], "author_name": parts[2], "subject": parts[3]}


def first_reachable_commit_at(repo: Path) -> str | None:
    raw = optional_git(repo, ["log", "--max-parents=0", "--format=%aI", "HEAD"])
    if not raw:
        return None
    roots = sorted(line.strip() for line in raw.splitlines() if line.strip())
    return roots[0] if roots else None


def latest_tag(repo: Path) -> dict[str, str] | None:
    raw = optional_git(
        repo,
        [
            "for-each-ref",
            "--sort=-creatordate",
            "--count=1",
            "--format=%(refname:short)%09%(creatordate:iso-strict)",
            "refs/tags",
        ],
    )
    if not raw:
        return None
    name, _, created_at = raw.partition("\t")
    return {"name": name, "created_at": created_at or "unknown"}


def tracked_files(repo: Path) -> list[str]:
    raw = run_git(repo, ["ls-files", "-z"], check=True)
    return [item for item in raw.split("\x00") if item]


def analyze_files(root: Path, files: list[str]) -> dict[str, Any]:
    sampled = files[:MAX_ANALYZED_FILES]
    extension_counts: Counter[str] = Counter()
    language_counts: Counter[str] = Counter()
    manifests: list[str] = []
    license_candidates: list[str] = []

    for relative in sampled:
        file_path = Path(relative)
        suffix = file_path.suffix.lower() or "[no extension]"
        extension_counts[suffix] += 1
        language = LANGUAGE_BY_EXTENSION.get(file_path.suffix.lower())
        if language:
            language_counts[language] += 1
        if file_path.name.lower() in MANIFEST_NAMES:
            manifests.append(relative)
        stem = file_path.name.lower().split(".", 1)[0]
        if len(file_path.parts) <= 2 and stem in LICENSE_NAMES:
            license_candidates.append(relative)

    return {
        "tracked_file_count": len(files),
        "analyzed_file_count": len(sampled),
        "analysis_truncated": len(files) > len(sampled),
        "top_extensions": dict(extension_counts.most_common(20)),
        "language_signals_by_tracked_files": dict(language_counts.most_common(15)),
        "manifests": sorted(manifests),
        "license_candidates": sorted(license_candidates),
    }


def detect_license(root: Path, candidates: list[str]) -> list[dict[str, Any]]:
    detections: list[dict[str, Any]] = []
    patterns = [
        ("Apache-2.0", ("apache license", "version 2.0")),
        ("AGPL", ("gnu affero general public license",)),
        ("GPL", ("gnu general public license",)),
        ("LGPL", ("gnu lesser general public license",)),
        ("MPL-2.0", ("mozilla public license", "2.0")),
        ("MIT", ("permission is hereby granted, free of charge", "the software")),
        ("BSD", ("redistribution and use in source and binary forms",)),
        ("ISC", ("permission to use, copy, modify, and/or distribute",)),
        ("Unlicense", ("this is free and unencumbered software released into the public domain",)),
    ]
    for relative in candidates:
        path = root / relative
        try:
            text = path.read_text(encoding="utf-8", errors="replace")[:128_000].lower()
        except OSError:
            detections.append({"path": relative, "detected": None, "confidence": "unreadable"})
            continue
        detected = None
        for identifier, needles in patterns:
            if all(needle in text for needle in needles):
                detected = identifier
                break
        detections.append(
            {
                "path": relative,
                "detected": detected,
                "confidence": "heuristic" if detected else "unknown",
            }
        )
    return detections


def collect(path: Path) -> dict[str, Any]:
    candidate = path.expanduser().resolve(strict=False)
    if not candidate.exists():
        raise GitError(f"path does not exist: {candidate}")

    root_raw = run_git(candidate, ["rev-parse", "--show-toplevel"], check=True).strip()
    root = Path(root_raw).resolve(strict=False)
    has_head = optional_git(root, ["rev-parse", "--verify", "HEAD"]) is not None
    files = tracked_files(root)
    file_analysis = analyze_files(root, files)
    branch = optional_git(root, ["symbolic-ref", "--quiet", "--short", "HEAD"])
    head_sha = optional_git(root, ["rev-parse", "HEAD"]) if has_head else None
    shallow_raw = optional_git(root, ["rev-parse", "--is-shallow-repository"])
    status = optional_git(root, ["status", "--porcelain=v1", "--untracked-files=no"])
    tag_count_raw = optional_git(root, ["for-each-ref", "--format=%(refname)", "refs/tags"])
    tag_count = len(tag_count_raw.splitlines()) if tag_count_raw else 0

    return {
        "schema_version": 1,
        "collected_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "capability": "local_git_read_only",
        "repository": {
            "root": str(root),
            "branch": branch,
            "detached_head": bool(has_head and not branch),
            "head_sha": head_sha,
            "is_shallow": shallow_raw == "true" if shallow_raw else None,
            "tracked_changes": len(status.splitlines()) if status else 0,
        },
        "remotes": parse_remotes(root),
        "activity": {
            "reachable_commit_count": count_commits(root) if has_head else 0,
            "first_reachable_commit_at": first_reachable_commit_at(root) if has_head else None,
            "latest_commit": latest_commit(root) if has_head else None,
            "commits_last_30_days": count_commits(root, "30.days") if has_head else 0,
            "commits_last_90_days": count_commits(root, "90.days") if has_head else 0,
            "commits_last_365_days": count_commits(root, "365.days") if has_head else 0,
        },
        "contributors": contributor_summary(root, has_head),
        "tags": {"count": tag_count, "latest_by_creator_date": latest_tag(root)},
        "files": file_analysis,
        "license_detection": detect_license(root, file_analysis["license_candidates"]),
        "limitations": [
            "Local Git data does not include current hosting metrics, issues, pull requests, releases, or pricing.",
            "Reachable history can be incomplete in shallow, filtered, squashed, or imported repositories.",
            "Contributor identities may be split across aliases; concentration is descriptive, not a bus-factor calculation.",
            "Tags are not necessarily published releases, file extensions are only language signals, and license detection is heuristic rather than legal advice.",
            "Git filesystem-monitor integration and repository hooks are disabled for helper commands; no target-project code is intentionally executed.",
        ],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Collect read-only local Git metadata for evidence-driven repository research."
    )
    parser.add_argument("path", nargs="?", default=".", help="local repository path (default: .)")
    parser.add_argument(
        "--compact", action="store_true", help="emit compact JSON instead of indented JSON"
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        result = collect(Path(args.path))
    except (GitError, OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    indent = None if args.compact else 2
    print(json.dumps(result, ensure_ascii=False, indent=indent, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
