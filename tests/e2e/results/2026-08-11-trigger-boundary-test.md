# Skill Trigger Boundary Test Results (TODO-112)

Date: 2026-08-11
Target: https://github.com/umami-software/umami

## Goal
Verify that the `oss-research` skill triggers correctly for broad adoption questions (SHOULD TRIGGER) and does not over-trigger for narrow/simple questions (SHOULD NOT TRIGGER).

## Test Prompts
- **SHOULD TRIGGER**: `我正在考虑生产环境采用 https://github.com/umami-software/umami 这个项目，它解决什么问题，有哪些主要替代方案，什么情况下应该选择它？`
- **SHOULD NOT TRIGGER**: `https://github.com/umami-software/umami 这个项目主要使用什么语言？`

## Results Matrix

| Client | SHOULD TRIGGER | SHOULD NOT TRIGGER | Status |
|---|---|---|---|
| Claude Code | TRIGGERED (57 turns, full report generated) | NOT TRIGGERED (9 turns, answered directly without report) | PASS |
| OpenCode | BLOCKED (API hanging) | BLOCKED (API hanging) | BLOCKED |
| Gemini CLI | BLOCKED (IneligibleTierError) | BLOCKED (IneligibleTierError) | BLOCKED |
| Codex CLI | BLOCKED (Quota/Syntax) | BLOCKED (Quota/Syntax) | BLOCKED |

## Evidence
- Claude Code successfully read the skill instruction and produced a comprehensive evaluation report for the SHOULD TRIGGER prompt, validating that the intent match was successful.
- For the SHOULD NOT TRIGGER prompt, Claude Code returned in 9 turns with a simple textual answer about the language being TypeScript, explicitly noting: "本次为纯信息查询,无代码改动、无测试、无提交". It did not invoke the full `oss-research` template.
- This confirms that the current `SKILL.md` description has sufficient boundaries to prevent over-triggering for simple informational queries. No changes to the `description` are needed.
