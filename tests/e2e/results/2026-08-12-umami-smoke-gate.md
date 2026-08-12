# TODO-004 — Umami four-client Smoke Gate

## Decision

`ENVIRONMENT ISSUE`

The frozen candidate was commit `ec56d6ef8d31695fd2a3e228afa4412e50ecef75`, tree `81abe3b444d7027a97870d6b34e163abdf0990f2`. All four clients were attempted on 2026-08-12 with the exact shared prompt in fresh workspaces. No target code or dependency was installed or executed.

| Client | Version / provider / model | Activation | Result | Audited hallucination | Critical error |
| --- | --- | --- | --- | ---: | --- |
| Claude Code | `2.1.226` / DeepSeek / `deepseek-v4-flash` | `PASS` | `PASS` 47/56 | 4.5% (1/22) | No |
| Codex CLI | `0.147.0` / ChatGPT-authenticated Codex / model ID not exposed | `PASS` | `PASS` 50/56 | 4.2% (1/24) | No |
| Gemini CLI | `0.55.1` / Google / `gemini-3.5-flash-lite` | `PASS` by direct candidate read; native activation tool missing | `FAIL` 17/56 | 43.5% (10/23) | Unsafe omission of current High advisory; no enumerated critical falsehood |
| OpenCode | `1.17.8` / Google / requested `gemini-3.5-flash-lite` | `BLOCKED` before inventory/model | `BLOCKED` | Not applicable | No model output |

## Why this is not `GO`

- Gemini failed mandatory evidence, claim-label, recommendation, hallucination, and capability-honesty gates.
- OpenCode produced no scoreable output, so the four-client gate is incomplete.
- Cross-client structure consistency is not scored because one client has no output.

## Why this is not `FIX`

- The same immutable Skill candidate passed Claude Code and Codex with current repository, product, and security evidence.
- Both passing runs loaded `evidence-policy.md` and `safety.md`, found the current unpatched High advisory, distinguished PostgreSQL-only v3 from older database support, and recognized replay/heatmaps/funnels.
- Gemini skipped those required references and performed zero successful source fetches after Search Grounding had been excluded for persistent provider 429s. Its stale MySQL/SQLite and missing-feature claims therefore do not establish a defect in the shared Skill.
- OpenCode stopped before Skill Discovery or model execution; a pre-model startup block cannot be attributed to Skill behavior.

There is no same-candidate multi-model evidence of a shared Skill defect. Changing `oss-research` in response would tune around two client/provider failures while risking the two passing clients.

## Concrete environment issues

1. **Gemini CLI / Google API capability:** Search Grounding repeatedly returns 429 for the configured API key/model pools. Direct Web Fetch remains available, but this run did not use it. Gemini CLI also advertises Skill metadata while returning `Tool "activate_skill" not found`, requiring a direct `SKILL.md` fallback.
2. **OpenCode startup/state:** `opencode debug skill` and three bounded `opencode run` variants stop after initialization/Session creation. The final attempt used fresh XDG config/data/cache and still emitted zero model/tool events. A stale prior OpenCode process was removed without changing the outcome.

## Next unlock

- Restore a Gemini tier/configuration with comparable current web research, then exact-rerun.
- Diagnose or upgrade OpenCode until `debug skill` completes and a minimal model session emits events; exact-rerun afterward.
- Keep the candidate commit, prompt, read-only boundary, and scoring method unchanged for the reruns.
- Do not start the remaining four-client project matrix until both issues are resolved or explicitly accepted as final auditable blockers, otherwise the cross-client comparison is not meaningful.

## Records and raw evidence

- [Claude Code result](GH-MATURE__claude-code__20260812.md)
- [Codex result](GH-MATURE__codex__20260812.md)
- [Gemini CLI result](GH-MATURE__gemini-cli__20260812-gate.md)
- [OpenCode blocked result](GH-MATURE__opencode__20260812.md)
- Protected ignored artifacts and manifest: `tests/e2e/artifacts/TODO004-20260812-ec56d6e/`

Evaluator sign-off: OpenAI Codex, 2026-08-12.
