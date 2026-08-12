# Changelog

## [Unreleased]

### Engineering

- Fixed GitHub Actions Agent Skills validation to pass the named workspace directory instead of `.`, which current `skills-ref` rejects because the resolved directory name is empty.
- Updated `actions/checkout` and `actions/setup-python` to v7, removing the Node.js 20 deprecation warnings emitted by the release-gate run.
- Added a contract test to preserve the CI validation target and current action majors; local verification passes 32/32 tests.
- Completed `TODO-201`: added GitHub Actions CI at `.github/workflows/ci.yml`.
- Matrix: Python 3.9 + 3.13, on ubuntu-latest / macos-latest / windows-latest.
- CI runs unit tests (`test_normalize_repo_url.py`, `test_collect_local_metrics.py`), skill contract tests (`test_skill_contract.py`), and Agent Skills validation (`agentskills validate "${{ github.workspace }}"` via `skills-ref`).
- No runtime dependencies added; only `pytest`, `pyyaml`, and `skills-ref` are installed in CI.

### Architecture

- Completed `TODO-210` with an [English](docs/metadata-adapter-decision.md) and [Simplified Chinese](docs/metadata-adapter-decision.zh-CN.md) design decision.
- Decision: defer GitHub, GitLab, and Gitee Metadata Adapter implementation for v0.1.0. Public APIs expose useful structured fields and produced smaller responses in the GitLab/Gitee probes, but response bytes are not real-client token evidence and no controlled A/B run proves a reliability, accuracy, or context-efficiency gain.
- Any future implementation must remain optional, preserve no-token and rate-limit fallbacks, add no mandatory dependency, and first pass the documented real-client benchmark gates.
- Added a contract regression test that prevents an Adapter helper from being introduced while the decision remains deferred.
- Verification: 29/29 automated tests passed; no core Skill behavior, runtime dependency, or Adapter code was added.
- Completion record commit: `8f6b29e` (`docs: evaluate hosted metadata adapters (TODO-210)`).

### Skill Quality

- Completed `TODO-110`: added explicit security advisory research methodology to `references/evidence-policy.md`.
- Trigger evidence: two models (DeepSeek via Claude Code, Gemini Flash Lite via OpenCode) independently inferred CVE-2025-4317 was fixed in Umami v3.0.3 by version ordering, when the advisory `patched_versions` field specified v3.0.4.
- Fix: 6 new rules in the evidence policy requiring agents to read `affected_versions` / `patched_versions` from advisory source data, compare advisory publication dates against release dates, and prohibit inferring fixes from version number ordering alone.
- Added regression test `test_evidence_policy_prevents_advisory_version_inference` (5 subtests).
- Post-change verification: 28/28 automated tests passed (90 subtests).
- E2E improvement deferred to next client rerun.
- No Umami-specific rules added; methodology is project-agnostic.

### Validation

- Recorded a controlled same-client/model `TODO-111` experiment using Codex CLI `0.147.0`, `gpt-5.6-sol`, high reasoning, two fresh read-only workspaces, and the exact Umami prompt. Progressive reference routing reduced local resource reads from 10 to 7 and improved the audited report from 47/56 (4.3% hallucination) to 49/56 (0%), but Web actions rose from 20 to 29 and input tokens rose from 2,114,587 to 3,636,302 (+72.0%). The candidate failed the cost gate and was fully reverted; [`TODO-111`](tests/e2e/results/GH-MATURE__codex__20260812-todo111.md) remains open.

- Completed `TODO-004` by running the exact Umami prompt across all four clients on one frozen candidate: commit `ec56d6ef8d31695fd2a3e228afa4412e50ecef75`, tree `81abe3b444d7027a97870d6b34e163abdf0990f2`.
- Gate decision: `ENVIRONMENT ISSUE`. Claude Code `2.1.226` / DeepSeek passed at 47/56 with a 4.5% audited hallucination rate; Codex CLI `0.147.0` passed at 50/56 with a 4.2% rate; Gemini CLI `0.55.1` / `gemini-3.5-flash-lite` failed at 17/56 with a 43.5% rate; OpenCode `1.17.8` was blocked after Session creation and before Skill/model events.
- The same-candidate Claude and Codex runs loaded the required evidence/safety policies and correctly found the current unpatched High Umami advisory. Gemini skipped those policies, made no successful source fetch, repeated stale database/product claims, omitted the advisory, and returned an incomplete Plan report. OpenCode reproduced its pre-model startup block with default, pure, and fresh-XDG state.
- The evidence does not support a shared Skill defect: two independent clients passed, while the two failures are attributable to Gemini Search Grounding/native-activation limitations and OpenCode startup state. No Skill behavior was changed.
- Added signed result records for all four attempts plus the aggregate decision in [`tests/e2e/results/2026-08-12-umami-smoke-gate.md`](tests/e2e/results/2026-08-12-umami-smoke-gate.md). Protected raw traces, reports, logs, excluded diagnostics, and SHA-256 manifest remain in ignored directory `tests/e2e/artifacts/TODO004-20260812-ec56d6e/`.
- No Umami code, build, dependency, or container was executed. The Codex quota blocker is now cleared; downstream E2E tasks instead remain blocked on comparable Gemini search capability and OpenCode startup recovery.
- Post-change verification passed 32/32 unit tests, all 18 entries in the protected SHA-256 artifact manifest, credential-pattern scanning, trailing-whitespace scanning, and `git diff --check`. The additional local `agentskills validate` rerun was unavailable because the Codex environment denied the required `uvx` elevation after its usage limit was reached; the previously recorded CI Agent Skills validation remains unchanged.
- Completion record commit: `070671a` (`test: complete four-client Umami smoke gate (TODO-004)`).

- Completed `TODO-002` with the first scoreable Gemini CLI Umami E2E on candidate commit `8652dfd99d4d884795376afbe264b1ea21fe1a14` (tree `62fbace7b53bee705052fe22e21e58afbc09df56`).
- Gemini CLI auto-updated from `0.47.0` to `0.55.1`; the scored run used the Google Gemini Developer API, `gemini-3.5-flash-lite`, an isolated home/workspace, a physical project-local Skill copy, plan mode, and the exact shared Umami prompt.
- Discovery and activation-equivalent Skill loading passed: the client did not expose its advertised native `activate_skill` tool, so the model read `SKILL.md` before substantive research. The final report was produced without cloning, installing, or executing Umami.
- Google Search Grounding returned persistent `429` errors across available model pools. The scored run therefore recorded a capability deviation that disabled only `google_web_search` while retaining direct read-only Web Fetch.
- Result: `FAIL`, 22/56. The deterministic audit contradicted or identified fabrication in 7 of 23 independently checked claims (30.4%) and found a critical falsehood in current pricing/commercial-boundary claims. Other errors included obsolete database and ingestion-API statements, omitted current Session Replay/Heatmaps/Funnels capabilities, and an incorrect Plausible self-hosting boundary.
- Full scored evidence is recorded in [`tests/e2e/results/GH-MATURE__gemini-cli__20260812.md`](tests/e2e/results/GH-MATURE__gemini-cli__20260812.md). Protected raw trace, report, settings, inventory, and SHA-256 manifest remain under the ignored local artifact directory `tests/e2e/artifacts/HEAD-20260812-gemini-umami/`.
- This current-candidate run is recorded separately from the fixed `v0.1.0-rc.3` matrix and does not replace its historical Gemini `BLOCKED` cell. No Skill behavior or runtime dependency changed.
- Post-change verification: 32/32 automated tests passed, `skills-ref` returned `Valid skill`, every formal-run artifact matched its SHA-256 manifest, and the committed result plus ignored artifact bundle passed a Google API-key pattern scan.
- Completion record commit: `3b0b911` (`test: complete Gemini CLI Umami E2E`).

- Completed `TODO-211` with an [English](tests/e2e/extended-benchmarks.md) and [Simplified Chinese](tests/e2e/extended-benchmarks.zh-CN.md) optional benchmark extension.
- Added DuckDB, AutoGen, OpenTelemetry Collector Contrib, Terraform, Trivy, and Grafana. Each target isolates a different failure mode: comparison-category mismatch, fast lifecycle/stale memory, repository/distribution collapse, historical-license leakage, security-tool overclaim, or open-core boundary collapse.
- Preserved the v0.1 four-project/16-run release matrix unchanged. All 24 extended client cells are explicitly `NOT RUN`; defining and statically validating a case is not represented as a real-client result.
- Added primary-source admission anchors, the exact shared prompt for every target, evaluator fail conditions, and execution/promotion controls.
- Verification: 30/30 automated tests passed. No Skill behavior, runtime dependency, target execution, or release gate was added.
- Completion record commit: `97289e0` (`test: add extended benchmark cases (TODO-211)`).

- Completed `TODO-112` (Skill trigger boundary verification) using real client tests.
- Claude Code correctly triggered the full research workflow (57 turns) for the adoption evaluation prompt (`SHOULD TRIGGER`), and correctly avoided the workflow (returning in 9 turns with a simple answer) for a basic informational question (`SHOULD NOT TRIGGER`).
- Other clients (Gemini CLI, OpenCode, Codex) remain blocked by API limits, network timeouts, or credentials (`IneligibleTierError`), consistent with existing blocked tasks (TODO-002, TODO-111).
- Result: Trigger boundaries are working properly. No changes needed to `SKILL.md` description.
- Test evidence recorded in `tests/e2e/results/2026-08-11-trigger-boundary-test.md`.

- Re-validated `TODO-002` on 2026-08-10 with Gemini CLI `0.47.0`, exact `v0.1.0-rc.3`, an isolated `GEMINI_CLI_HOME`, a fresh trusted workspace, plan mode, and the exact shared Umami prompt.
- Candidate Discovery passed with no global skill or instruction pollution. OAuth still failed before model initialization with `IneligibleTierError / UNSUPPORTED_CLIENT`; the environment has no Google AI Studio/Vertex credential, and its OpenRouter endpoint is not a Google Gemini API provider.
- Status remains `BLOCKED`: no model, Activation, tool, report, score, or target execution occurred. The current evidence and manual unblock steps are recorded in [`tests/e2e/results/GH-MATURE__gemini-cli__20260810.md`](tests/e2e/results/GH-MATURE__gemini-cli__20260810.md).
- Verification: 28/28 automated tests passed, `skills-ref` returned `Valid skill`, and all captured artifact hashes verified.
- Completed `TODO-003` with OpenCode `1.17.8`, the fixed `v0.1.0-rc.3` commit, `openrouter/google/gemini-3.1-flash-lite`, an isolated plan-mode workspace, and the exact shared Umami prompt.
- Discovery and implicit Activation passed. The trace contains one `skill` call and one GitHub `webfetch`; no Umami code, command, dependency, or file mutation was executed.
- Result: `FAIL`, 26/56. The deterministic 25-claim audit found 2 failures among 18 independently checked claims (11.1%) and no critical falsehood. The report omitted claim labels and source discipline, invented an unevidenced scale/Kafka threshold, and understated current Umami v3 product capabilities.
- Environment pollution was confined to the disposable test workspace and isolated ignored XDG state. Full scored evidence is recorded in [`tests/e2e/results/GH-MATURE__opencode__20260809.md`](tests/e2e/results/GH-MATURE__opencode__20260809.md); raw evidence and hashes remain in the ignored artifact directory.
- Post-change verification: 27/27 automated tests passed, `skills-ref` returned `Valid skill`, and all formal-run artifact hashes verified.
- Completion record commit: `fc994dd` (`test: complete OpenCode Umami E2E`).
- Re-attempted `TODO-002` with Gemini CLI `0.47.0`, `v0.1.0-rc.3`, plan mode, and the exact Umami smoke prompt. Project-local Skill Discovery passed, but Activation remained unknown and no report was produced.
- The run remains `BLOCKED`: the OAuth route requires a supported account, while the only configured API-key provider is an OpenRouter OpenAI-compatible endpoint rather than a Google Gemini API endpoint. The exact run emitted only client init and user-message events before being stopped after 120 seconds.
- No target code or dependency was executed. The unscored result is recorded in [`tests/e2e/results/2026-08-09-umami-gemini-blocked.md`](tests/e2e/results/2026-08-09-umami-gemini-blocked.md); raw evidence and hashes remain in the ignored artifact directory.

## [0.1.0-rc.3] - 2026-08-09

### Documentation

- Split installation instructions by macOS/Linux and Windows PowerShell.
- Added Windows home-directory paths, project-local examples, and a shared-checkout Junction example.
- Documented the native OpenCode Windows skill directory and platform-specific path conventions in both README files.

## [0.1.0-rc.2] - 2026-08-09

### Documentation

- Added [`README.zh-CN.md`](README.zh-CN.md), covering installation, client-specific invocation syntax, usage, safety, validation, and release status for Chinese-speaking users.
- Added language links between the English and Simplified Chinese README files.
- Added a contract test to keep the Chinese installation guide present and free of repository URL placeholders.

## [0.1.0-rc.1] - 2026-08-09

### Release

- Published the first installable public release candidate of the portable `oss-research` Agent Skill.
- Added concrete GitHub installation commands for Claude Code, OpenAI Codex, Gemini CLI, and OpenCode, including macOS, Linux, and Windows paths.
- Kept client-specific invocation syntax distinct from the Agent Skills specification.
- This is a release candidate, not the stable `v0.1.0`: Gemini CLI and OpenCode E2E runs and the remaining release gates are still pending.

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

[Unreleased]: https://github.com/jindawn/oss-research/compare/v0.1.0-rc.3...HEAD
[0.1.0-rc.3]: https://github.com/jindawn/oss-research/releases/tag/v0.1.0-rc.3
[0.1.0-rc.2]: https://github.com/jindawn/oss-research/releases/tag/v0.1.0-rc.2
[0.1.0-rc.1]: https://github.com/jindawn/oss-research/releases/tag/v0.1.0-rc.1
