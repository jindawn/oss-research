from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import normalize_repo_url  # noqa: E402


class NormalizeRepositoryTargetTests(unittest.TestCase):
    def test_github_web_route_becomes_repository_root(self) -> None:
        result = normalize_repo_url.normalize(
            "https://github.com/openai/codex/tree/main/codex-cli"
        )
        self.assertEqual(result["platform"], "github")
        self.assertEqual(result["repository_path"], "openai/codex")
        self.assertEqual(result["canonical"], "https://github.com/openai/codex")

    def test_gitee_is_not_rewritten_as_github(self) -> None:
        result = normalize_repo_url.normalize("https://gitee.com/mirrors/redis.git")
        self.assertEqual(result["platform"], "gitee")
        self.assertEqual(result["host"], "gitee.com")
        self.assertEqual(result["repository_path"], "mirrors/redis")

    def test_nested_gitlab_group_and_web_route(self) -> None:
        result = normalize_repo_url.normalize(
            "https://gitlab.com/group/subgroup/project/-/tree/main"
        )
        self.assertEqual(result["platform"], "gitlab")
        self.assertEqual(result["namespace"], "group/subgroup")
        self.assertEqual(result["name"], "project")

    def test_codeberg_and_sourcehut(self) -> None:
        codeberg = normalize_repo_url.normalize(
            "https://codeberg.org/forgejo/forgejo/src/branch/forgejo"
        )
        sourcehut = normalize_repo_url.normalize("https://git.sr.ht/~sircmpwn/scdoc")
        self.assertEqual(codeberg["repository_path"], "forgejo/forgejo")
        self.assertEqual(codeberg["platform"], "codeberg")
        self.assertEqual(sourcehut["repository_path"], "~sircmpwn/scdoc")
        self.assertEqual(sourcehut["platform"], "sourcehut")

    def test_self_hosted_scp_remote_is_preserved(self) -> None:
        result = normalize_repo_url.normalize(
            "git@git.example.internal:platform/research.git"
        )
        self.assertEqual(result["kind"], "remote")
        self.assertEqual(result["platform"], "generic")
        self.assertEqual(result["transport"], "ssh-scp")
        self.assertEqual(result["clone_url"], "git@git.example.internal:platform/research.git")

    def test_http_credentials_are_redacted(self) -> None:
        result = normalize_repo_url.normalize(
            "https://alice:super-secret@git.example.com/team/project.git?access_token=query-secret#fragment-secret"
        )
        serialized = json.dumps(result)
        self.assertNotIn("alice", serialized)
        self.assertNotIn("super-secret", serialized)
        self.assertNotIn("query-secret", serialized)
        self.assertNotIn("fragment-secret", serialized)
        self.assertIn("redacted", serialized.lower())

    def test_nonstandard_scp_username_is_redacted(self) -> None:
        result = normalize_repo_url.normalize(
            "oauth-token-value@git.example.com:team/project.git"
        )
        serialized = json.dumps(result)
        self.assertNotIn("oauth-token-value", serialized)
        self.assertIn("<redacted-user>", serialized)

    def test_ambiguous_shorthand_remains_host_agnostic(self) -> None:
        result = normalize_repo_url.normalize("owner/project")
        self.assertEqual(result["kind"], "shorthand")
        self.assertIsNone(result["platform"])
        self.assertIsNone(result["host"])
        self.assertIn("do not assume", result["warnings"][0].lower())

    def test_existing_local_path_is_resolved(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            result = normalize_repo_url.normalize(temporary)
        self.assertEqual(result["kind"], "local")
        self.assertTrue(result["exists"])
        self.assertEqual(result["transport"], "filesystem")

    def test_cli_emits_machine_readable_json(self) -> None:
        completed = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "normalize_repo_url.py"),
                "ssh://git@gitlab.example.com:2222/group/project.git",
                "--compact",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        result = json.loads(completed.stdout)
        self.assertEqual(result["host"], "gitlab.example.com:2222")
        self.assertEqual(result["platform"], "generic")
        self.assertEqual(result["name"], "project")


if __name__ == "__main__":
    unittest.main()
