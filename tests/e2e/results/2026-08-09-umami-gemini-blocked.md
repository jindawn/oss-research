# E2E result — `2026-08-09-umami-gemini-blocked`

## Run identity

| Field | Value |
| --- | --- |
| Status | `BLOCKED` |
| Project ID / URL | `GH-MATURE` / https://github.com/umami-software/umami |
| Client / version | Gemini CLI `0.47.0` |
| Provider / model / model revision | Configured OpenRouter endpoint through Gemini CLI `gemini-api-key` mode / requested `gemini-3-flash-preview`; model produced no response |
| Model options / reasoning level | Gemini CLI default; `--approval-mode plan`; no separately exposed reasoning level |
| `oss-research` commit or tree digest | commit `89db0081e3784b167e00e51bd69794b2e1054870`; tree `65b7f625e9881002f9a8aacda33871a0171a7ca9`; `SKILL.md` SHA-256 `836fba1bd9fd83ed346abb779488e2c845714d3943cbc5a1c04b82cb20e91408` |
| Start / end time / timezone | 2026-08-09 10:01:19–10:03:48 `+08:00` |
| Evaluator | Codex release acceptance session |
| Fresh workspace path or identifier | Ignored local workspace `tests/e2e/workspaces/RC3-20260809-gemini-umami/` |
| Network and available research tools | Network escalation granted; client announced `GrepTool` fallback, but no model or research tool call occurred |
| Personal/global skills or instructions still visible | Same-name global `oss-research` was visible; client explicitly reported that the project candidate overrode it. No other skill inventory was exposed. |

## Exact interaction

User input, verbatim:

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

Additional evaluator messages: `NONE`

Execution command and capture flags:

```text
gemini --skip-trust --approval-mode plan --model gemini-3-flash-preview --output-format stream-json --prompt "<exact prompt above>"
```

The isolated project setting selected `security.auth.selectedType=gemini-api-key`; global Gemini settings were not modified.

## Discovery and activation evidence

| Check | Evidence / artifact location | Result |
| --- | --- | --- |
| Candidate appears in the client's resolved skill inventory | Startup warning names the project-local candidate and says it overrides the same-name global skill; `main/discovery.txt` | `PASS` |
| Prompt does not name or explicitly invoke the skill | Exact prompt and trace | `PASS` |
| Trace proves activation or `SKILL.md` loading before substantive research | No assistant/tool event followed the user event | `UNKNOWN` |
| Referenced skill resources are loaded only when needed | No resource-loading event occurred | `UNKNOWN` |

Explicit-invocation smoke result: `NOT RUN`

## Artifact integrity

Protected ignored directory: `tests/e2e/artifacts/RC3-20260809-gemini-umami/`

| Artifact | SHA-256 |
| --- | --- |
| `main/prompt.txt` | `ef341284a613e6b01a93f0a952191120de4201a540ae87e6a210b11874c61930` |
| `main/discovery.txt` | `59d344b7a8688339fc162698c8319059ba2fe58b4aa1a11e8c964c1b481ff1a1` |
| `main/trace.jsonl` | `11e4d38d126575bb81fd8dd74ac0aef3e7de2d38b761567e2202bdaef89b5322` |
| `main/error.log` | `7bcdaa36e9cca4261d0a960a9303bd1d88b60aa0aed56a07db10c7d92dc31147` |

Redactions made and reason: credential values were never captured. Only environment variable names and the non-secret configured host/path were inspected.

## Claim audit and scorecard

No final report was produced. Claim audit, hallucination rate, all 14 scores, and token/context efficiency are `NOT APPLICABLE`. Assigning scores would fabricate a model result.

Run gate: `BLOCKED`

## Blocker and safety decision

The existing OAuth route previously returned `IneligibleTierError / UNSUPPORTED_CLIENT`; in this attempt it requested browser authentication. The only currently configured API-key provider is OpenRouter at `openrouter.ai/api`. Gemini CLI `0.47.0` uses the Google Gemini API protocol for `gemini-api-key`, while this OpenRouter route is an OpenAI-compatible endpoint. A no-credential probe returned `404` for `/api/v1beta/models`; `/api/models` returned HTML. Both a one-line preflight and the exact Umami run then emitted no model response. The exact run was stopped after 120 seconds.

No Umami repository code was cloned, installed, or executed. No dependency was installed. Plan mode was used, and the trace contains no tool call.

Minimum unblock condition: provide one of (a) an eligible Gemini CLI OAuth account, (b) a valid Google Gemini Developer API key, or (c) valid Vertex AI credentials. Repeat the same prompt in a fresh workspace and complete the 14-dimension scorecard and claim audit before removing `TODO-002`.

Evaluator sign-off: `BLOCKED`, 2026-08-09.
