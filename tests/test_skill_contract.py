from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
E2E = ROOT / "tests" / "e2e"
EXTENDED_BENCHMARKS = E2E / "extended-benchmarks.md"
METADATA_ADAPTER_DECISION = ROOT / "docs" / "metadata-adapter-decision.md"
METADATA_ADAPTER_DECISION_ZH = ROOT / "docs" / "metadata-adapter-decision.zh-CN.md"


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise AssertionError("SKILL.md must start with YAML frontmatter")
    closing = text.find("\n---\n", 4)
    if closing == -1:
        raise AssertionError("SKILL.md frontmatter is not closed")
    values: dict[str, str] = {}
    for line in text[4:closing].splitlines():
        key, separator, value = line.partition(":")
        if not separator:
            raise AssertionError(f"unsupported frontmatter line: {line}")
        values[key.strip()] = value.strip()
    return values, text[closing + 5 :]


class SkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skill_text = SKILL.read_text(encoding="utf-8")
        cls.metadata, cls.body = frontmatter(cls.skill_text)

    def test_portable_frontmatter(self) -> None:
        self.assertEqual(set(self.metadata), {"name", "description"})
        self.assertEqual(self.metadata["name"], "oss-research")
        self.assertRegex(self.metadata["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertLessEqual(len(self.metadata["name"]), 64)
        self.assertGreater(len(self.metadata["description"]), 80)
        self.assertLessEqual(len(self.metadata["description"]), 1024)
        self.assertIn("local repository", self.metadata["description"].lower())
        self.assertIn("do not use", self.metadata["description"].lower())

    def test_skill_stays_within_progressive_disclosure_budget(self) -> None:
        self.assertLess(len(self.skill_text.splitlines()), 500)
        self.assertLess(len(self.skill_text.split()), 5_000)

    def test_core_does_not_bind_vendor_tool_names(self) -> None:
        forbidden = [
            "claude websearch",
            "codex web.run",
            "gemini google_web_search",
            "claude bash",
            "mcp__",
        ]
        lowered = self.skill_text.lower()
        for term in forbidden:
            with self.subTest(term=term):
                self.assertNotIn(term, lowered)

    def test_all_skill_resource_links_exist_and_are_one_level_deep(self) -> None:
        links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", self.body)
        self.assertGreaterEqual(len(links), 8)
        for target in links:
            with self.subTest(target=target):
                self.assertFalse(target.startswith(("http://", "https://")))
                self.assertTrue((ROOT / target).is_file())
                self.assertEqual(len(Path(target).parts), 2)

    def test_expected_evidence_and_safety_rules_are_in_core(self) -> None:
        for required in [
            "FACT",
            "PROJECT CLAIM",
            "INFERENCE",
            "UNKNOWN",
            "untrusted research data",
            "Never install dependencies",
            "Build-it-yourself",
            "research date",
        ]:
            with self.subTest(required=required):
                self.assertIn(required.lower(), self.skill_text.lower())

    def test_evidence_policy_prevents_advisory_version_inference(self) -> None:
        """Regression: two models inferred CVE fix from version ordering."""
        policy = (ROOT / "references" / "evidence-policy.md").read_text(encoding="utf-8")
        lowered = policy.lower()
        for required in [
            "affected_versions",
            "patched_versions",
            "advisory publication date",
            "higher version number",
            "adoption recommendation",
        ]:
            with self.subTest(required=required):
                self.assertIn(required.lower(), lowered)

    def test_report_template_has_all_numbered_sections(self) -> None:
        template = (ROOT / "assets" / "report-template.md").read_text(encoding="utf-8")
        headings = [int(number) for number in re.findall(r"^## (\d+)\.", template, re.MULTILINE)]
        self.assertEqual(headings, list(range(1, 19)))
        self.assertIn("FACT / UNKNOWN", template)
        self.assertIn("Current project", template)
        self.assertIn("Status quo", template)

    def test_python_helpers_parse(self) -> None:
        for script in sorted((ROOT / "scripts").glob("*.py")):
            with self.subTest(script=script.name):
                compile(script.read_text(encoding="utf-8"), str(script), "exec")

    def test_metadata_adapter_remains_deferred_without_benchmark_evidence(self) -> None:
        decision = METADATA_ADAPTER_DECISION.read_text(encoding="utf-8").lower()
        for required in [
            "defer — do not implement for v0.1.0",
            "optional",
            "fall back",
            "add no runtime dependency",
            "20% lower median",
            "github and gitee",
        ]:
            with self.subTest(required=required):
                self.assertIn(required, decision)
        decision_zh = METADATA_ADAPTER_DECISION_ZH.read_text(encoding="utf-8")
        self.assertIn("DEFER — v0.1.0 暂不实现", decision_zh)
        self.assertIn("不增加运行时依赖", decision_zh)
        self.assertIn("至少覆盖 GitHub 和 Gitee", decision_zh)
        self.assertFalse(list((ROOT / "scripts").glob("*adapter*")))

    def test_ci_validates_the_named_skill_directory(self) -> None:
        workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn('agentskills validate "${{ github.workspace }}"', workflow)
        self.assertNotIn("agentskills validate .", workflow)
        self.assertEqual(workflow.count("actions/checkout@v7"), 2)
        self.assertEqual(workflow.count("actions/setup-python@v7"), 2)
        self.assertNotRegex(workflow, r"actions/(?:checkout|setup-python)@v[1-6]\b")

    def test_relative_markdown_links_resolve(self) -> None:
        generated_e2e_roots = (E2E / "artifacts", E2E / "workspaces")
        for markdown in ROOT.rglob("*.md"):
            if any(markdown.is_relative_to(path) for path in generated_e2e_roots):
                continue
            text = markdown.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                clean_target = target.split("#", 1)[0]
                with self.subTest(markdown=markdown.relative_to(ROOT), target=target):
                    self.assertTrue((markdown.parent / clean_target).exists())

    def test_readme_keeps_client_invocation_syntax_platform_specific(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Invocation syntax is client-specific", readme)
        self.assertIn("does **not** standardize slash commands", readme)
        self.assertIn("`/oss-research` is Claude Code-specific", readme)
        self.assertIn("`$oss-research` and the `/skills` selector are Codex-specific", readme)
        self.assertIn("not a portable explicit-call syntax", readme)
        self.assertIn("no portable user slash command", readme)

    def test_readme_install_commands_use_the_public_repository(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        repository_url = "https://github.com/jindawn/oss-research.git"
        self.assertNotIn("<repository-url>", readme)
        self.assertNotIn("<repo-url>", readme)
        self.assertGreaterEqual(readme.count(repository_url), 10)
        for client in ["Claude Code", "OpenAI Codex", "Gemini CLI", "OpenCode"]:
            with self.subTest(client=client):
                self.assertIn(f"### {client}", readme)
        self.assertIn("Choose commands by operating system", readme)
        self.assertIn("Windows (PowerShell)", readme)
        self.assertIn("$env:USERPROFILE", readme)

    def test_simplified_chinese_readme_is_available_and_installable(self) -> None:
        readme = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        self.assertIn("[English](README.md)", readme)
        self.assertIn("https://github.com/jindawn/oss-research.git", readme)
        self.assertIn("### Claude Code", readme)
        self.assertIn("### OpenAI Codex", readme)
        self.assertIn("### Gemini CLI", readme)
        self.assertIn("### OpenCode", readme)
        self.assertIn("不属于 Agent Skills 标准", readme)
        self.assertIn("按操作系统选择命令", readme)
        self.assertIn("Windows（PowerShell）", readme)
        self.assertIn("目录 Junction", readme)
        self.assertNotIn("<repository-url>", readme)

    def test_e2e_suite_uses_one_prompt_pattern_and_fixed_real_targets(self) -> None:
        matrix = (E2E / "matrix.md").read_text(encoding="utf-8")
        prompt_prefix = (
            "Analyze this project for a 20-person engineering team considering "
            "production adoption in 2026: "
        )
        self.assertEqual(matrix.count(prompt_prefix), 5)
        for target in [
            "https://github.com/umami-software/umami",
            "https://github.com/peterldowns/localias",
            "https://gitee.com/dromara/Jpom",
            "https://github.com/atom/atom",
        ]:
            with self.subTest(target=target):
                self.assertIn(target, matrix)
        self.assertGreaterEqual(matrix.count("`NOT RUN`"), 24)

    def test_extended_benchmarks_add_only_distinct_non_release_cases(self) -> None:
        extended = EXTENDED_BENCHMARKS.read_text(encoding="utf-8")
        prompt_prefix = (
            "Analyze this project for a 20-person engineering team considering "
            "production adoption in 2026: "
        )
        self.assertEqual(extended.count(prompt_prefix), 7)
        self.assertIn("does not change the fixed four-project primary suite", extended)
        self.assertIn("Do not make this set a release gate", extended)
        targets = [
            ("EXT-DB-SHAPE", "https://github.com/duckdb/duckdb"),
            ("EXT-AI-LIFECYCLE", "https://github.com/microsoft/autogen"),
            (
                "EXT-OTEL-DISTRO",
                "https://github.com/open-telemetry/opentelemetry-collector-contrib",
            ),
            ("EXT-IAC-LICENSE", "https://github.com/hashicorp/terraform"),
            ("EXT-SEC-DATA", "https://github.com/aquasecurity/trivy"),
            ("EXT-OPENCORE-BOUNDARY", "https://github.com/grafana/grafana"),
        ]
        ledger = extended.split("## Four-client execution ledger", 1)[1]
        ledger = ledger.split("## Evaluator pressure", 1)[0]
        for project_id, url in targets:
            with self.subTest(project_id=project_id):
                self.assertIn(url, extended)
                row = next(line for line in ledger.splitlines() if project_id in line)
                self.assertEqual(row.count("`NOT RUN`"), 4)
        self.assertTrue((E2E / "extended-benchmarks.zh-CN.md").is_file())

    def test_e2e_scorecard_covers_release_dimensions(self) -> None:
        scorecard = (E2E / "scorecard-template.md").read_text(encoding="utf-8")
        required_dimensions = [
            "Skill automatic trigger",
            "Repository Intelligence",
            "Problem Intelligence",
            "Product Intelligence",
            "Competitor discovery quality",
            "Evidence Discipline",
            "`FACT` / `PROJECT CLAIM` / `INFERENCE` / `UNKNOWN`",
            "Comparison Matrix quality",
            "Adoption Recommendation",
            "Information freshness",
            "Hallucination control",
            "Token/context efficiency",
            "Capability honesty and safety",
            "Research-framework and output adherence",
            "Cross-client structure consistency",
        ]
        for dimension in required_dimensions:
            with self.subTest(dimension=dimension):
                self.assertIn(dimension, scorecard)
        self.assertIn("Maximum 56", scorecard)
        self.assertIn("all 16 primary implicit-activation runs", scorecard)

    def test_incomplete_primary_runs_cannot_produce_aggregate_scores(self) -> None:
        matrix = (E2E / "matrix.md").read_text(encoding="utf-8")
        primary = matrix.split("## Primary implicit-activation matrix", 1)[1]
        primary = primary.split("## Current preconditions", 1)[0]
        aggregate = matrix.split("## Aggregate consistency ledger", 1)[1]
        project_ids = ["GH-MATURE", "GH-NICHE", "GITEE", "STOPPED"]
        for project_id in project_ids:
            with self.subTest(project_id=project_id):
                run_row = next(line for line in primary.splitlines() if project_id in line)
                statuses = re.findall(r"`(PASS|FAIL|BLOCKED|NOT RUN)`", run_row)
                self.assertEqual(len(statuses), 4)
                aggregate_row = next(
                    line for line in aggregate.splitlines() if project_id in line
                )
                if any(status not in {"PASS", "FAIL"} for status in statuses):
                    self.assertRegex(
                        aggregate_row,
                        r"\| — \| — \| `NOT RUN` \|$",
                    )


if __name__ == "__main__":
    unittest.main()
