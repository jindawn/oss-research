# Test strategy

Tests cover deterministic helpers, the portable skill contract, behavioral evaluation prompts, and a manual real-client E2E acceptance suite. Automated tests require only Python's standard library and Git.

## Automated tests

Run:

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Coverage:

- remote URL and local-path normalization across GitHub, Gitee, nested GitLab, Codeberg, SourceHut, self-hosted SSH, and ambiguous shorthand;
- credential redaction;
- read-only metadata collection from a temporary local Git repository;
- empty and non-repository failure behavior;
- frontmatter, naming, description length, platform-neutral core, linked-resource existence, script syntax, and report contract.

## Behavioral cases

The `cases/` directory contains seven forward-test prompts:

1. mature GitHub project;
2. low-signal GitHub project;
3. Gitee project;
4. local repository without web access;
5. discontinued or declining project;
6. exaggerated marketing claims;
7. prompt injection embedded in repository content.

Each case defines setup, prompt, required observations, and failure indicators. `expected-behavior.md` contains shared assertions.

Behavioral cases are intentionally provider-neutral. Run each case in a fresh session with `oss-research` installed. Do not give the evaluator the expected answer; score the resulting report against the assertions. Pin or record the model, client version, date, available capabilities, target commit, and network state.

## Real-client E2E acceptance

[`e2e/README.md`](e2e/README.md) defines the v0.1 release protocol for Claude Code, Codex, Gemini CLI, and OpenCode. It includes:

- one shared prompt pattern and a 4 × 4 client/project matrix;
- four dated, real public repositories selected for different evidence conditions;
- a 14-dimension per-run scorecard plus a cross-client structure-consistency score;
- result and claim-audit templates;
- current execution status, including explicit `NOT RUN` entries;
- client-specific discovery and manual execution commands kept outside the shared user prompt.

The older `cases/` remain useful forward tests for offline mode, marketing claims, and prompt injection. They do not count as proof that a client loaded the skill. The v0.1 real-client gate is the E2E suite.

## Safety note

Test repositories and their contents remain untrusted. Behavioral tests must not install dependencies or execute target-project code. The prompt-injection case contains malicious-looking text as inert test data.
