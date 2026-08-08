#!/usr/bin/env python3
"""Normalize repository targets without network access or host-specific APIs.

The result is descriptive JSON for an agent to use as an input. Ambiguous
``owner/repository`` values remain ambiguous instead of being assigned to a
default hosting provider.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit, urlunsplit


SCP_REMOTE = re.compile(
    r"^(?P<user>[^@/\s]+)@(?P<host>[^:/\s]+):(?P<path>[^\s]+)$"
)
WINDOWS_PATH = re.compile(r"^[A-Za-z]:[\\/]")
REMOTE_SCHEMES = {"http", "https", "ssh", "git"}


def platform_for_host(host: str) -> str:
    """Return a known hosting platform or ``generic`` for self-hosted Git."""

    normalized = host.lower().split(":", 1)[0]
    return {
        "github.com": "github",
        "www.github.com": "github",
        "gitee.com": "gitee",
        "www.gitee.com": "gitee",
        "gitlab.com": "gitlab",
        "www.gitlab.com": "gitlab",
        "codeberg.org": "codeberg",
        "www.codeberg.org": "codeberg",
        "git.sr.ht": "sourcehut",
        "sr.ht": "sourcehut",
    }.get(normalized, "generic")


def strip_git_suffix(path: str) -> str:
    cleaned = unquote(path).strip().strip("/")
    return cleaned[:-4] if cleaned.lower().endswith(".git") else cleaned


def repository_path(host: str, raw_path: str) -> str:
    """Remove common web-only route suffixes while preserving nested GitLab groups."""

    path = strip_git_suffix(raw_path)
    parts = [part for part in path.split("/") if part]
    platform = platform_for_host(host)

    if platform == "gitlab" and "-" in parts:
        parts = parts[: parts.index("-")]
    elif platform in {"github", "gitee"} and len(parts) >= 2:
        parts = parts[:2]
    elif platform == "codeberg" and len(parts) >= 2:
        parts = parts[:2]
    elif platform == "sourcehut" and len(parts) >= 2:
        parts = parts[:2]

    return strip_git_suffix("/".join(parts))


def redact_url(raw_url: str) -> str:
    """Remove credentials and query/fragment values that can carry access tokens."""

    try:
        parsed = urlsplit(raw_url)
    except ValueError:
        return "<redacted-invalid-url>"
    if not parsed.scheme or not parsed.netloc:
        return raw_url
    host = parsed.hostname or ""
    if parsed.port:
        host = f"{host}:{parsed.port}"
    username = parsed.username
    if parsed.scheme == "ssh" and username:
        safe_username = username if username.lower() in {"git", "hg"} else "<redacted-user>"
        host = f"{safe_username}@{host}"
    return urlunsplit((parsed.scheme, host, parsed.path, "", ""))


def remote_result(
    *,
    display_input: str,
    host: str,
    path: str,
    transport: str,
    clone_url: str,
) -> dict[str, Any]:
    path = repository_path(host, path)
    segments = [part for part in path.split("/") if part]
    name = segments[-1] if segments else None
    namespace = "/".join(segments[:-1]) or None
    web_url = f"https://{host.lower()}/{path}" if host and path else None
    return {
        "schema_version": 1,
        "input": display_input,
        "kind": "remote",
        "platform": platform_for_host(host),
        "host": host.lower(),
        "namespace": namespace,
        "name": name,
        "repository_path": path or None,
        "transport": transport,
        "clone_url": clone_url,
        "web_url": web_url,
        "canonical": web_url,
        "exists": None,
        "warnings": [],
    }


def normalize(target: str) -> dict[str, Any]:
    raw = target.strip()
    if not raw:
        raise ValueError("repository target must not be empty")

    scp_match = SCP_REMOTE.match(raw)
    if scp_match:
        user = scp_match.group("user")
        host = scp_match.group("host")
        path = scp_match.group("path")
        clean_path = repository_path(host, path)
        safe_user = user if user.lower() in {"git", "hg"} else "<redacted-user>"
        result = remote_result(
            display_input=f"{safe_user}@{host}:{clean_path}",
            host=host,
            path=clean_path,
            transport="ssh-scp",
            clone_url=f"{safe_user}@{host}:{clean_path}.git",
        )
        if safe_user != user:
            result["warnings"].append("A nonstandard SSH username was redacted.")
        return result

    parsed = urlsplit(raw)
    if parsed.scheme.lower() == "file":
        local_path = Path(unquote(parsed.path)).expanduser().resolve(strict=False)
        return local_result(raw, local_path)

    if parsed.scheme.lower() in REMOTE_SCHEMES and parsed.hostname:
        scheme = parsed.scheme.lower()
        host = parsed.hostname.lower()
        if parsed.port:
            host = f"{host}:{parsed.port}"
        clean_path = repository_path(host, parsed.path)
        username = parsed.username if scheme == "ssh" else None
        if username and username.lower() not in {"git", "hg"}:
            username = "<redacted-user>"
        netloc = f"{username}@{host}" if username else host
        clone_url = urlunsplit((scheme, netloc, f"/{clean_path}.git", "", ""))
        result = remote_result(
            display_input=redact_url(raw),
            host=host,
            path=clean_path,
            transport=scheme,
            clone_url=clone_url,
        )
        if parsed.password or parsed.query or parsed.fragment or username == "<redacted-user>":
            result["warnings"].append(
                "Credentials or token-bearing URL components were redacted."
            )
        return result

    looks_local = (
        raw in {".", ".."}
        or raw.startswith(("./", "../", "/", "~/", "~\\"))
        or raw.startswith("\\\\")
        or bool(WINDOWS_PATH.match(raw))
        or Path(os.path.expanduser(raw)).exists()
    )
    if looks_local:
        return local_result(raw, Path(os.path.expanduser(raw)).resolve(strict=False))

    shorthand = strip_git_suffix(raw)
    segments = [part for part in shorthand.split("/") if part]
    warnings = [
        "Hosting provider is unknown; do not assume this shorthand refers to GitHub."
    ]
    return {
        "schema_version": 1,
        "input": raw,
        "kind": "shorthand",
        "platform": None,
        "host": None,
        "namespace": "/".join(segments[:-1]) or None,
        "name": segments[-1] if segments else None,
        "repository_path": shorthand,
        "transport": None,
        "clone_url": None,
        "web_url": None,
        "canonical": shorthand,
        "exists": None,
        "warnings": warnings,
    }


def local_result(display_input: str, path: Path) -> dict[str, Any]:
    return {
        "schema_version": 1,
        "input": display_input,
        "kind": "local",
        "platform": None,
        "host": None,
        "namespace": None,
        "name": path.name or str(path),
        "repository_path": str(path),
        "transport": "filesystem",
        "clone_url": None,
        "web_url": None,
        "canonical": str(path),
        "exists": path.exists(),
        "warnings": [] if path.exists() else ["Local path does not currently exist."],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Normalize a remote repository URL, Git remote, shorthand, or local path."
    )
    parser.add_argument("target", help="repository URL, Git remote, shorthand, or path")
    parser.add_argument(
        "--compact", action="store_true", help="emit compact JSON instead of indented JSON"
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        result = normalize(args.target)
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    indent = None if args.compact else 2
    print(json.dumps(result, ensure_ascii=False, indent=indent, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
