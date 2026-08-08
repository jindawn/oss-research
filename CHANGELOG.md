# Changelog

## Unreleased

### Validation

- Completed `TODO-001`: exact-reran the Umami E2E with Claude Code 2.1.226, the DeepSeek Anthropic-compatible endpoint, `deepseek-v4-flash`, High reasoning, the shared prompt, and frozen `oss-research RC1`.
- RC under test: commit `b92e4c7ccf4fc1e22b32649c28e35bf18737e0c4`, tree `32042fe39e24f7f1b8427687a2e3cfcdf1cb61ce`.
- Discovery and automatic Activation both passed; no Umami code or dependency was executed.
- Result: `FAIL`, 35/56. The 25-claim audit found 2 failures among 23 independently checkable claims (8.7%) and one critical security falsehood.
- Reproduction verdict: `安全公告错误是否复现：YES`. The model again claimed CVE-2026-4317 was fixed in 3.0.3. Unlike the first run, it found GHSA-3xx8-742v-m4mq, but improperly treated the primary repository advisory as a possible listing artifact.
- This result satisfies the evidence trigger for future `TODO-110`; no Skill behavior or RC core file was changed during `TODO-001`.
- Full raw trace, report, audit, blocked preflight attempt and SHA-256 manifest are stored in the ignored local artifact directory `tests/e2e/artifacts/RC1-20260809-claude-deepseek-rerun2/`.
- Post-change verification: 25/25 automated tests passed and `skills-ref` returned `Valid skill`.
- Completion record commit: `441c3b0` (`test: record Claude DeepSeek Umami E2E rerun`).
