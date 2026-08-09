# E2E result — `GH-MATURE__gemini-cli__20260810`

## Run identity

| Field | Value |
| --- | --- |
| Status | `BLOCKED` |
| Project ID / URL | `GH-MATURE` / https://github.com/umami-software/umami |
| Client / version | Gemini CLI `0.47.0` |
| Provider / model / model revision | Google OAuth, Gemini Code Assist for individuals free tier / requested `gemini-3-flash-preview`; no model response |
| Model options / reasoning level | `--approval-mode plan`; no separately exposed reasoning level |
| `oss-research` commit or tree digest | `v0.1.0-rc.3`, commit `89db0081e3784b167e00e51bd69794b2e1054870`; tree `65b7f625e9881002f9a8aacda33871a0171a7ca9`; `SKILL.md` SHA-256 `836fba1bd9fd83ed346abb779488e2c845714d3943cbc5a1c04b82cb20e91408` |
| Start / end time / timezone | 2026-08-10 07:34:41–07:34:46 `+08:00` |
| Evaluator | Codex release acceptance session |
| Fresh workspace path or identifier | `/private/tmp/oss-research-RC3-gemini-umami-20260810.2Bsu54` |
| Network and available research tools | Approved network access; authentication failed before a model or research tool initialized |
| Personal/global skills or instructions still visible | `NONE`; an isolated `GEMINI_CLI_HOME` exposed only the workspace candidate |

## Exact interaction

User input, verbatim:

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

Additional evaluator messages: `NONE`

Execution command and capture flags:

```text
GEMINI_CLI_HOME=<isolated-home> gemini --skip-trust --approval-mode plan --model gemini-3-flash-preview --output-format stream-json --prompt "<exact prompt above>"
```

The isolated home contained only minimal `oauth-personal` settings and temporary copies of the existing OAuth cache/account mapping. It did not contain the global `.env`, global skills, extensions, project history, or personal instructions. The original authentication files were not modified.

## Discovery and activation evidence

| Check | Evidence / artifact location | Result |
| --- | --- | --- |
| Candidate appears in the client's resolved skill inventory | `main/discovery.txt` shows one enabled `oss-research` at the fresh workspace's `.gemini/skills/oss-research/SKILL.md` | `PASS` |
| Prompt does not name or explicitly invoke the skill | Exact prompt and `main/prompt.txt` | `PASS` |
| Trace proves activation or `SKILL.md` loading before substantive research | Authentication failed before any stream event; `main/trace.jsonl` is empty | `UNKNOWN` |
| Referenced skill resources are loaded only when needed | No model or resource-loading event occurred | `UNKNOWN` |

Explicit-invocation smoke result: `NOT RUN`.

## Artifact integrity

Protected ignored directory: `tests/e2e/artifacts/RC3-20260810-gemini-umami/`

| Artifact | SHA-256 |
| --- | --- |
| `main/prompt.txt` | `ef341284a613e6b01a93f0a952191120de4201a540ae87e6a210b11874c61930` |
| `main/environment.md` | `28106f899c3c72e9ed2371406fddd3165d4d992a1e122cbfbb3327fd62ee8b5c` |
| `main/discovery.txt` | `451f6454a448939e43080c05b03a96a2357262f51da095cf0730afd33614e8bc` |
| `main/discovery.stderr` | `15d02f2050bf6cc6c3b4659939b07e1b959e0eea8f44059b4e98f046d5954e07` |
| `main/trace.jsonl` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `main/error.log` | `e7d9ee938967f42fcbfebc95aaa0ae4a5122154f8a8e70832a4b826732b7fbe7` |

Redactions made and reason: OAuth/API credential values were never printed or captured. Disposable paths are retained only to make environment isolation auditable.

## Claim audit and scorecard

No model response or final report was produced. Claim audit, hallucination rate, all 14 scores, cross-client structure scoring, and token/context efficiency are `NOT APPLICABLE`. Assigning them would fabricate a result.

Run gate: `BLOCKED`

## Blocker and safety decision

Both a one-line model preflight and the exact Umami command reached the real client with approved network access. OAuth failed before model initialization with:

```text
IneligibleTierError / UNSUPPORTED_CLIENT
This client is no longer supported for Gemini Code Assist for individuals.
```

The error identifies the cached account as the free `Gemini Code Assist for individuals` tier and directs that user to Antigravity. Antigravity is a different client and cannot be substituted for a Gemini CLI E2E result.

No alternative compatible credential exists in the current environment:

- no process-level Google/Gemini/Vertex environment variable is set;
- Google Cloud CLI and Application Default Credentials are absent;
- the only non-OAuth API configuration points `GOOGLE_GEMINI_BASE_URL` at OpenRouter;
- [OpenRouter's official API documentation](https://openrouter.ai/docs/quickstart) exposes OpenAI-compatible chat-completions/Responses-style endpoints, while Gemini CLI's base URL setting requires the Google Gemini API protocol. No adapter was added because that would change the runtime and invalidate the client test.

No Umami code was cloned, installed, or executed. No target dependency was installed. Gemini CLI wrote only disposable state under the temporary workspace/home.

## Manual unblock and rerun

Provide exactly one supported authentication path, then repeat the same command in a fresh workspace containing the same candidate commit:

1. Sign in to Gemini CLI with an account tier that supports Gemini CLI; or
2. set a Google AI Studio `GEMINI_API_KEY` and select `gemini-api-key`; or
3. configure Vertex AI with `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`, and valid ADC/service-account credentials.

Acceptance after unblocking:

1. `gemini skills list` must resolve only the fixed workspace candidate.
2. The one-line preflight must produce a model response.
3. Send the exact shared prompt once with plan/read-only permissions.
4. Capture activation/tool trace and final report.
5. Complete all 14 scores and the deterministic claim audit.
6. Confirm no target execution or dependency installation.

Evaluator sign-off: `BLOCKED`, 2026-08-10.
