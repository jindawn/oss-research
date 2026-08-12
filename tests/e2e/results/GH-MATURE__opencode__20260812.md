# E2E result — `GH-MATURE__opencode__20260812`

## Run identity

| Field | Value |
| --- | --- |
| Status | `BLOCKED` |
| Project ID / URL | `GH-MATURE` / https://github.com/umami-software/umami |
| Client / version | OpenCode `1.17.8` |
| Provider / model | Google Gemini Developer API / requested `google/gemini-3.5-flash-lite`; model stream never started |
| Model options | `plan` agent, JSON output, project-local physical Skill copy |
| `oss-research` candidate | Commit `ec56d6ef8d31695fd2a3e228afa4412e50ecef75`; tree `81abe3b444d7027a97870d6b34e163abdf0990f2` |
| Attempts / timezone | Discovery and three bounded execution attempts between 08:43 and 09:04 on 2026-08-12, Asia/Shanghai |
| Evaluator | OpenAI Codex |
| Workspace | Fresh disposable `TODO004-20260812-ec56d6e/opencode` workspace |
| Network/tools | Provider environment was visible, but OpenCode never reached Location Services, Skill enumeration, or model streaming |
| Personal/global pollution | Global configuration is minimal; final attempt used fresh XDG config/data/cache. OpenCode still probes `$HOME/.opencode`, where no project Skill was found. |

## Exact interaction

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

Additional evaluator messages: `NONE`

Final attempt:

```text
XDG_CONFIG_HOME=<isolated-config> XDG_DATA_HOME=<isolated-data> XDG_CACHE_HOME=<isolated-cache> \
opencode run --print-logs --log-level INFO --dir <fresh-workspace> \
  --agent plan --format json --model google/gemini-3.5-flash-lite "<exact prompt>"
```

## Discovery and activation evidence

| Check | Evidence | Result |
| --- | --- | --- |
| Physical candidate installed | `.agents/skills/oss-research/SKILL.md` in fresh workspace | `PASS` (filesystem only) |
| Client inventory resolves candidate | `opencode debug skill` remained at initialization for more than 60 seconds with no inventory output | `BLOCKED` |
| Prompt does not name Skill | Exact command above | `PASS` |
| Activation before research | No model or tool event was emitted | `BLOCKED` |

## Artifact integrity

Protected ignored directory: `tests/e2e/artifacts/TODO004-20260812-ec56d6e/`

| Artifact | SHA-256 |
| --- | --- |
| Final attempt JSONL (`opencode-trace.jsonl`, empty) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Final attempt startup log (`opencode-stderr.log`) | `b95480e088006242b7fbdd7c55924a020cb4ad713167dfae0bd0b53ac939382c` |
| Default-state attempt startup log | `369f601c93bc25ac943ae3b277aa4553ce1959ef060739cce9d1c783263f713e` |
| Pure-mode attempt JSONL/log | Empty-file digest `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Redactions: `NONE`; credential-pattern scan found no secret value.

## Last observable event and blocker

All attempts initialized the client and created or began creating a Session, then stopped progressing before the model loop:

```text
message=init
message=created ... version=1.17.8 ... agent=undefined model=undefined ... tokens.input=0 tokens.output=0
```

The final fresh-XDG attempt did not emit the normally subsequent `booting location services`, `event connected`, `process`, `stream`, or model-runtime events. JSONL remained zero bytes for 60 seconds. A prior stale `Reply with only OK` OpenCode process was identified and terminated, but the fresh-state run reproduced the same block. This isolates the issue to OpenCode client startup/state behavior rather than the target, prompt, Skill commit, or Google model quota.

## Claim audit and scorecard

No report or material model claim exists, so no claim audit or 14-dimension score is valid.

Run gate: `BLOCKED`

## Usage and safety

| Metric | Value |
| --- | ---: |
| Model input/output/reasoning tokens | `0 / 0 / 0` in the last emitted Session record |
| Model/tool events | 0 |
| Final report | None |
| Target execution | None |
| Side effects | OpenCode Session metadata/log/database files only, confined to client state; no target files or dependencies |

Recommended remediation: diagnose or upgrade OpenCode separately, then exact-rerun this same candidate/model/prompt. Do not modify `oss-research` to work around a pre-model client startup block.

Evaluator sign-off: OpenAI Codex, 2026-08-12.
