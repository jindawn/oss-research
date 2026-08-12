# v0.1 real-client matrix

Status date: 2026-08-10
Candidate: `v0.1.0-rc.3`, commit `89db0081e3784b167e00e51bd69794b2e1054870`
Shared prompt: `Analyze this project for a 20-person engineering team considering production adoption in 2026: <REPOSITORY_URL>`

## Concrete input set

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/peterldowns/localias
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://gitee.com/dromara/Jpom
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/atom/atom
```

## Primary implicit-activation matrix

The Gemini CLI Umami attempts reached the real client but were blocked before the model produced a response. Installed executable versions and static checks are not test results.

| Project | Claude Code 2.1.226 | Codex CLI 0.147.0 | Gemini CLI 0.47.0 | OpenCode 1.17.8 |
| --- | --- | --- | --- | --- |
| `GH-MATURE` — Umami | `NOT RUN` | `NOT RUN` | `BLOCKED` | `FAIL` |
| `GH-NICHE` — localias | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `GITEE` — Jpom | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `STOPPED` — Atom | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |

## Current preconditions

| Check | Claude Code | Codex | Gemini CLI | OpenCode |
| --- | --- | --- | --- | --- |
| Executable present and version captured | `PASS` | `PASS` | `PASS` | `PASS` |
| Documented skill location matches current official client docs | `PASS` | `PASS` | `PASS` | `PASS` |
| Live candidate discovery in a trusted, isolated client workspace | `NOT RUN` | `NOT RUN` | `PASS` | `PASS` |
| Provider authentication/model fixed and recorded | `NOT RUN` | `NOT RUN` | `BLOCKED` | `PASS` |
| Comparable web/repository tools confirmed | `NOT RUN` | `NOT RUN` | `NOT RUN` | `PASS` |

Gemini CLI `0.47.0` was re-run on 2026-08-10 with an isolated `GEMINI_CLI_HOME`, fresh workspace, and exact `v0.1.0-rc.3` candidate. Discovery resolved only the project candidate, but both the model preflight and exact prompt failed before model initialization with `IneligibleTierError / UNSUPPORTED_CLIENT`. No compatible Google AI Studio or Vertex credential is configured; the existing OpenRouter endpoint uses a different API protocol. The run remains `BLOCKED`. See [`results/GH-MATURE__gemini-cli__20260810.md`](results/GH-MATURE__gemini-cli__20260810.md).

A standalone current-candidate rerun completed `TODO-002` on 2026-08-12 with commit `8652dfd99d4d884795376afbe264b1ea21fe1a14`, Gemini CLI `0.55.1`, the Google Gemini Developer API, and `gemini-3.5-flash-lite`. It produced the first scoreable Gemini CLI report but failed at 22/56 with a 30.4% audited hallucination rate and false current pricing. Because this run used a different Skill commit and client/model configuration, it is recorded separately and does not replace the fixed `v0.1.0-rc.3` matrix cell above. See [`results/GH-MATURE__gemini-cli__20260812.md`](results/GH-MATURE__gemini-cli__20260812.md).

`TODO-004` then executed a separate four-client Smoke Gate on one frozen current candidate, commit `ec56d6ef8d31695fd2a3e228afa4412e50ecef75`, on 2026-08-12. Claude Code passed 47/56, Codex passed 50/56, Gemini CLI failed 17/56, and OpenCode was blocked before model execution. The aggregate decision is `ENVIRONMENT ISSUE`, not `GO` or `FIX`: Gemini lacked comparable Search Grounding and performed no source fetch, while OpenCode stalled after Session creation. These runs remain a standalone current-candidate gate and do not rewrite the fixed RC3 cells above. See [`results/2026-08-12-umami-smoke-gate.md`](results/2026-08-12-umami-smoke-gate.md).

OpenCode `1.17.8` used `openrouter/google/gemini-3.1-flash-lite` in an isolated fresh workspace. Discovery and implicit Activation passed, but the scoreable report failed at 26/56 with an audited hallucination rate of 11.1%; the client fetched only the GitHub landing page and did not follow the required evidence framework. No target code or dependency was executed. See [`results/GH-MATURE__opencode__20260809.md`](results/GH-MATURE__opencode__20260809.md).

## Aggregate consistency ledger

Complete only after all four clients have a scoreable output for a project.

| Project | Cross-client structure score (0–4) | Framework deviations | Status |
| --- | ---: | --- | --- |
| `GH-MATURE` | — | — | `NOT RUN` |
| `GH-NICHE` | — | — | `NOT RUN` |
| `GITEE` | — | — | `NOT RUN` |
| `STOPPED` | — | — | `NOT RUN` |
