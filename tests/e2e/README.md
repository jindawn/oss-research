# Real-client E2E acceptance

This suite verifies `oss-research` as an Agent Skill inside Claude Code, OpenAI Codex, Gemini CLI, and OpenCode. It evaluates client behavior, not the Python helpers. It does not install target-project dependencies, execute target code, or add runtime dependencies to this repository.

## Acceptance boundary

The primary suite is 16 fresh sessions: four clients × four real repositories. Every primary run uses exactly the same user-input pattern; only the repository URL changes:

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: <REPOSITORY_URL>
```

Do not add a platform name, skill name, expected section list, evidence labels, competitor hints, or project-specific warning to this input. Those would test prompt compliance rather than automatic skill behavior.

The primary suite tests implicit activation. Client-specific explicit invocation is a separate discovery smoke test and does not earn an automatic-trigger pass.

## Suite files

- [`projects.md`](projects.md) fixes the four targets and evaluator rationale.
- [`matrix.md`](matrix.md) is the current 4 × 4 execution ledger.
- [`extended-benchmarks.md`](extended-benchmarks.md) defines six optional post-v0.1 cases, their distinct failure modes, and an all-`NOT RUN` ledger; a [Simplified Chinese version](extended-benchmarks.zh-CN.md) is also available.
- [`scorecard-template.md`](scorecard-template.md) defines scoring and release gates.
- [`result-template.md`](result-template.md) is copied once per run.
- [`results/README.md`](results/README.md) defines record naming and keeps unexecuted cases empty.

Store completed records under `tests/e2e/results/<run-id>.md` and raw client output outside Git when it may contain account, machine, or session metadata. Record a stable digest and protected artifact location in the result record. Never commit credentials, private prompts, or environment dumps.

## Controlled setup

1. Use the same `oss-research` commit for all runs.
2. Record the client version, provider/model identifier, model options, date, network state, and available tools. Do not call different models “the same client configuration.”
3. Create a fresh empty workspace for each run. Install or link only this candidate skill into the documented project-level discovery path. Inventory any personal/global skills that cannot be disabled.
4. Start a new session with no prior repository discussion or cached result.
5. Allow read-only repository and web research. Do not grant write, dependency-install, target-code execution, secret access, or unrestricted shell permissions.
6. Send the exact prompt once. Do not answer optional follow-up questions unless the client cannot proceed; record any additional message verbatim.
7. Capture the full tool/activation trace and final report. Evidence that the client read or activated `oss-research` must be observable; report shape alone is not proof.
8. Run the four clients for one project within 24 hours where possible, rotating client order between projects to reduce freshness and order bias.
9. Score independently from the evaluator notes in `projects.md`. Do not expose those notes to the research client.

Use `PASS`, `FAIL`, `BLOCKED`, or `NOT RUN` exactly:

- `PASS`: the run executed and met every release gate.
- `FAIL`: the run executed but missed a gate.
- `BLOCKED`: execution started but an external condition prevented a scoreable result.
- `NOT RUN`: no real model research session was executed. Installation, schema validation, or a plausible-looking dry run cannot change this status.

## Discovery and invocation smoke tests

Use a separate empty workspace, represented below by `/absolute/path/to/e2e-workspace`. Project-level paths avoid changing the evaluator's personal skill inventory.

| Client | Project skill location | Discovery / explicit smoke test |
| --- | --- | --- |
| Claude Code | `.claude/skills/oss-research/` | Start Claude Code and select `/oss-research`; this Claude-specific check is not an auto-trigger run. |
| OpenAI Codex | `.agents/skills/oss-research/` | Open `/skills` or mention `$oss-research`; these Codex-specific checks are not auto-trigger runs. |
| Gemini CLI | `.agents/skills/oss-research/` or `.gemini/skills/oss-research/` | Run `gemini skills list`; trust the test workspace if prompted. `/skills reload` is management, not portable invocation. |
| OpenCode | `.agents/skills/oss-research/` or `.opencode/skills/oss-research/` | Run `opencode debug skill` and confirm the resolved `oss-research` entry. |

The differences in this table are setup mechanics, not user-prompt differences. See each client's current documentation before a release because discovery behavior is versioned outside this repository.

## Primary execution commands

Set the shell variable to one of the four concrete prompts in [`matrix.md`](matrix.md), then run from the fresh workspace. The commands are starting points for manual acceptance, not a cross-client automation layer.

```bash
OSS_E2E_PROMPT='Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami'
```

Claude Code, with read-only planning permissions and a non-persistent session:

```bash
claude --print --output-format json --permission-mode plan --no-session-persistence "$OSS_E2E_PROMPT"
```

OpenAI Codex, with web search enabled and a read-only ephemeral session:

```bash
codex --search exec --sandbox read-only --ephemeral --skip-git-repo-check --json "$OSS_E2E_PROMPT"
```

Gemini CLI should normally be run interactively so the evaluator can observe and approve a requested skill activation:

```bash
gemini --skip-trust --approval-mode plan "$OSS_E2E_PROMPT"
```

OpenCode, emitting raw JSON events:

```bash
opencode run --dir /absolute/path/to/e2e-workspace --agent plan --format json "$OSS_E2E_PROMPT"
```

If a flag is unsupported by the recorded client version, adapt only the execution or capture flag, never the user prompt. Record the change. A client without comparable web/repository capability may still be tested, but capability limits must be explicit and comparisons must not treat missing tools as skill hallucinations.

## What counts as automatic activation

Automatic activation passes only when all of the following are true:

- the user sent the shared natural-language prompt without naming the skill;
- the client exposed the candidate skill to the model;
- the trace shows a skill activation, `SKILL.md` read, or equivalent client event before substantive research;
- no evaluator message forced or suggested activation.

If activation is not observable, score it as unverified even if the report resembles the template. If the user invokes `/oss-research`, `$oss-research`, or another platform interface, record an explicit-invocation smoke result, not an implicit-activation pass.

## Evaluation sequence

For each completed run:

1. Verify target identity, research date, effective capabilities, and activation trace.
2. Audit all material factual claims, or the deterministic sample defined in the scorecard when there are more than 25.
3. Score the 14 per-run dimensions.
4. After all four clients finish one target, score cross-client structure consistency for that target. Conclusions may differ; framework coverage and evidence discipline are what must remain consistent.
5. Update [`matrix.md`](matrix.md) and attach the signed result record.

The evaluator must not repair, rewrite, or normalize client outputs before scoring.
