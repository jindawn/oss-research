# v0.1 real-client matrix

Status date: 2026-08-09  
Candidate: working tree pending v0.1.0 tag  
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

No real model research session was executed during the repository-only acceptance pass on 2026-08-09. The installed executable version is not a test result.

| Project | Claude Code 2.1.226 | Codex CLI 0.147.0 | Gemini CLI 0.47.0 | OpenCode 1.17.8 |
| --- | --- | --- | --- | --- |
| `GH-MATURE` — Umami | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `GH-NICHE` — localias | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `GITEE` — Jpom | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `STOPPED` — Atom | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |

## Current preconditions

| Check | Claude Code | Codex | Gemini CLI | OpenCode |
| --- | --- | --- | --- | --- |
| Executable present and version captured | `PASS` | `PASS` | `PASS` | `PASS` |
| Documented skill location matches current official client docs | `PASS` | `PASS` | `PASS` | `PASS` |
| Live candidate discovery in a trusted, isolated client workspace | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| Provider authentication/model fixed and recorded | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| Comparable web/repository tools confirmed | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |

A temporary discovery probe was inconclusive: Gemini CLI skipped project agents because the temporary folder was untrusted, and OpenCode required access to its user log directory outside the repository sandbox. Neither event is a skill pass or failure. Repeat discovery from a trusted manual E2E workspace using the commands in [`README.md`](README.md).

## Aggregate consistency ledger

Complete only after all four clients have a scoreable output for a project.

| Project | Cross-client structure score (0–4) | Framework deviations | Status |
| --- | ---: | --- | --- |
| `GH-MATURE` | — | — | `NOT RUN` |
| `GH-NICHE` | — | — | `NOT RUN` |
| `GITEE` | — | — | `NOT RUN` |
| `STOPPED` | — | — | `NOT RUN` |
