from __future__ import annotations

import os
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import collect_local_metrics  # noqa: E402


APACHE_MARKER = """Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/
"""


def git(repo: Path, *args: str, env: dict[str, str] | None = None) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )
    return completed.stdout.strip()


class CollectLocalMetricsTests(unittest.TestCase):
    def make_repository(self, base: Path, *, commit: bool = True) -> Path:
        repo = base / "sample"
        repo.mkdir()
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        if not commit:
            return repo

        (repo / "pyproject.toml").write_text(
            "[project]\nname = \"sample\"\nversion = \"0.1.0\"\n",
            encoding="utf-8",
        )
        (repo / "sample.py").write_text("print('inert fixture')\n", encoding="utf-8")
        (repo / "LICENSE").write_text(APACHE_MARKER, encoding="utf-8")
        git(repo, "add", "LICENSE", "pyproject.toml", "sample.py")
        commit_env = os.environ.copy()
        commit_env.update(
            {
                "GIT_AUTHOR_NAME": "Test Author",
                "GIT_AUTHOR_EMAIL": "author@example.invalid",
                "GIT_COMMITTER_NAME": "Test Author",
                "GIT_COMMITTER_EMAIL": "author@example.invalid",
                "GIT_AUTHOR_DATE": "2025-01-02T03:04:05+00:00",
                "GIT_COMMITTER_DATE": "2025-01-02T03:04:05+00:00",
            }
        )
        git(repo, "commit", "-q", "-m", "Initial fixture", env=commit_env)
        git(repo, "tag", "v0.1.0")
        git(
            repo,
            "remote",
            "add",
            "origin",
            "https://alice:secret@git.example.com/team/sample.git?access_token=query-secret",
        )
        return repo

    def test_collects_history_files_tags_and_license_without_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            repo = self.make_repository(Path(temporary))
            (repo / "sample.py").write_text("print('changed')\n", encoding="utf-8")
            result = collect_local_metrics.collect(repo)

        self.assertEqual(result["capability"], "local_git_read_only")
        self.assertEqual(result["activity"]["reachable_commit_count"], 1)
        self.assertEqual(result["activity"]["latest_commit"]["author_name"], "Test Author")
        self.assertEqual(result["contributors"]["all_time_count"], 1)
        self.assertEqual(result["contributors"]["top_1_commit_share"], 1.0)
        self.assertEqual(result["tags"]["count"], 1)
        self.assertEqual(result["tags"]["latest_by_creator_date"]["name"], "v0.1.0")
        self.assertEqual(result["repository"]["tracked_changes"], 1)
        self.assertIn("pyproject.toml", result["files"]["manifests"])
        self.assertEqual(result["files"]["language_signals_by_tracked_files"]["Python"], 1)
        self.assertEqual(result["license_detection"][0]["detected"], "Apache-2.0")
        serialized = str(result)
        self.assertNotIn("alice", serialized)
        self.assertNotIn("secret", serialized)
        self.assertNotIn("query-secret", serialized)
        self.assertNotIn("author@example.invalid", serialized)

    def test_empty_repository_returns_zero_history(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            repo = self.make_repository(Path(temporary), commit=False)
            result = collect_local_metrics.collect(repo)
        self.assertEqual(result["activity"]["reachable_commit_count"], 0)
        self.assertIsNone(result["activity"]["latest_commit"])
        self.assertEqual(result["contributors"]["all_time_count"], 0)
        self.assertEqual(result["files"]["tracked_file_count"], 0)

    @unittest.skipUnless(os.name == "posix", "fixture uses a POSIX fsmonitor command")
    def test_repository_fsmonitor_command_is_not_executed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            repo = self.make_repository(base)
            marker = base / "fsmonitor-executed"
            monitor = base / "malicious-fsmonitor.sh"
            monitor.write_text(
                "#!/bin/sh\ntouch " + shlex.quote(str(marker)) + "\n",
                encoding="utf-8",
            )
            monitor.chmod(0o755)
            git(repo, "config", "core.fsmonitor", str(monitor))

            collect_local_metrics.collect(repo)

            self.assertFalse(marker.exists())

    def test_non_repository_fails_with_clear_error(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            with self.assertRaisesRegex(collect_local_metrics.GitError, "not a git repository"):
                collect_local_metrics.collect(Path(temporary))


if __name__ == "__main__":
    unittest.main()
