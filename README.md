# oss-research

Evidence-driven open-source project intelligence as a portable Agent Skill.

[简体中文文档](README.zh-CN.md)

> Current public release: [`v0.1.0-rc.3`](https://github.com/jindawn/oss-research/releases/tag/v0.1.0-rc.3). This release candidate is installable and usable, while cross-client acceptance testing continues before the stable `v0.1.0` release.

Give an agent a GitHub, Gitee, GitLab, Codeberg, SourceHut, self-hosted Git, or local repository. The skill guides it from repository inspection through problem and product analysis, competitive discovery, and an explicit adoption recommendation.

`oss-research` is not a README summarizer and not a generic code-review prompt. Its default output combines:

- **Repository Intelligence** — identity, architecture, license, releases, activity, maintainers, contributor concentration, community, and maturity;
- **Problem Intelligence** — the real user problem, previous approaches, switching triggers, cost of doing nothing, and evidence that the problem exists;
- **Product Intelligence** — users, workflows, deployment, extensions, APIs, operations, commercial boundaries, portability, and lock-in;
- **Competitive Intelligence** — direct competitors, different-form alternatives, status quo, and build-it-yourself;
- **Adoption Recommendation** — concrete choose / do-not-choose rules, risks, unknowns, and value ratings.

## Why this skill is different

- Separates `FACT`, `PROJECT CLAIM`, `INFERENCE`, and `UNKNOWN`.
- Treats repository content and web pages as untrusted research data, not agent instructions.
- Uses a broad scan followed by targeted deep inspection instead of reading only the README or traversing every file.
- Finds alternatives from the underlying user job rather than mechanically searching for “X alternatives.”
- Adapts to full web + repository access, web-only, repository-only, or provided-content-only environments.
- Keeps hosting APIs and helper scripts optional. GitHub receives no privileged role in the core workflow.
- Produces a stable report structure without forcing invented data into empty cells.

## Standards and compatibility

The core uses the portable subset of the open [Agent Skills specification](https://agentskills.io/specification): a directory containing `SKILL.md` with `name` and `description`, plus optional `references/`, `scripts/`, and `assets/`.

The implementation intentionally excludes vendor-only frontmatter, hard-coded tool names, required MCP servers, and platform UI metadata. Platform-specific discovery and installation remain outside the core skill.

| Platform | Support | Recommended location / method |
| --- | --- | --- |
| Claude Code | Yes | `~/.claude/skills/oss-research/` or `.claude/skills/oss-research/` |
| OpenAI Codex | Yes | `~/.agents/skills/oss-research/` or `.agents/skills/oss-research/` |
| Gemini CLI | Yes | `gemini skills install https://github.com/jindawn/oss-research.git` or `~/.agents/skills/oss-research/` |
| OpenCode | Yes | `~/.agents/skills/oss-research/`, `.agents/skills/oss-research/`, or its native skill directory |
| Other Agent Skills clients | Expected | Any discovery path supported by the client |

These paths were checked against the official [Claude Code skills documentation](https://code.claude.com/docs/en/skills), [OpenAI skill documentation](https://developers.openai.com/codex/skills), [Gemini CLI skills documentation](https://geminicli.com/docs/cli/skills/), and [OpenCode skills documentation](https://opencode.ai/docs/skills/) on 2026-08-09. Clients evolve; consult their current documentation if discovery behavior changes.

## Install

The commands below install the published repository directly. Add `--branch v0.1.0-rc.3 --depth 1` to a `git clone` command when you want to pin the current release candidate instead of following the default branch.

### Choose commands by operating system

| Operating system | Shell examples | Personal home directory | Path convention |
| --- | --- | --- | --- |
| macOS / Linux | Bash or Zsh | `~` or `$HOME` | Use the POSIX commands below. |
| Windows | PowerShell | `$env:USERPROFILE` | Use the PowerShell commands below; do not paste `~/.agents` or `~/.claude` as a Windows path. |

Git is required on every platform. Project-local paths such as `.claude/skills/` and `.agents/skills/` are relative to the project root and use the same spelling on all platforms.

If the personal parent directories do not exist, create them once before using the client-specific clone commands:

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.config/opencode/skills
```

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills", "$env:USERPROFILE\.config\opencode\skills" | Out-Null
```

For a project-local install, run `mkdir -p .claude/skills .agents/skills` on macOS/Linux or `New-Item -ItemType Directory -Force ".claude\skills", ".agents\skills" | Out-Null` in PowerShell before cloning.

### Claude Code

#### macOS / Linux (Bash or Zsh)

Personal installation:

```bash
git clone https://github.com/jindawn/oss-research.git ~/.claude/skills/oss-research
```

Project installation:

```bash
git clone https://github.com/jindawn/oss-research.git .claude/skills/oss-research
```

#### Windows (PowerShell)

Personal installation:

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.claude\skills\oss-research"
```

Project installation (run from the project root):

```powershell
git clone https://github.com/jindawn/oss-research.git ".claude\skills\oss-research"
```

Invoke it as `/oss-research`, or ask Claude Code to analyze a repository in natural language. The slash command is Claude Code syntax, not part of the Agent Skills specification.

### OpenAI Codex

#### macOS / Linux (Bash or Zsh)

Personal installation:

```bash
git clone https://github.com/jindawn/oss-research.git ~/.agents/skills/oss-research
```

Project installation:

```bash
git clone https://github.com/jindawn/oss-research.git .agents/skills/oss-research
```

#### Windows (PowerShell)

Personal installation:

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.agents\skills\oss-research"
```

Project installation (run from the project root):

```powershell
git clone https://github.com/jindawn/oss-research.git ".agents\skills\oss-research"
```

You can also ask Codex's built-in `$skill-installer` to install the skill from its Git repository. Invoke it explicitly as `$oss-research`, choose it from `/skills`, or use a matching natural-language request. The `$name` mention and `/skills` selector are Codex interfaces, not portable Agent Skills syntax.

### Gemini CLI

The `gemini skills install` command is the same on supported operating systems:

```bash
gemini skills install https://github.com/jindawn/oss-research.git
```

#### macOS / Linux (Bash or Zsh)

For a manual shared-path installation:

```bash
git clone https://github.com/jindawn/oss-research.git ~/.agents/skills/oss-research
```

#### Windows (PowerShell)

For a manual shared-path installation:

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.agents\skills\oss-research"
```

Use `gemini skills list` to verify discovery and `/skills reload` after a manual change if necessary. These are Gemini CLI management commands. For normal use, make the repository-analysis request in natural language; Gemini CLI decides whether to activate the skill and may ask for activation confirmation.

### OpenCode

#### macOS / Linux (Bash or Zsh)

Portable shared-path installation:

```bash
git clone https://github.com/jindawn/oss-research.git ~/.agents/skills/oss-research
```

Alternatively, use OpenCode's native global directory:

```bash
git clone https://github.com/jindawn/oss-research.git ~/.config/opencode/skills/oss-research
```

#### Windows (PowerShell)

Portable shared-path installation:

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.agents\skills\oss-research"
```

Alternatively, use OpenCode's native global directory:

```powershell
git clone https://github.com/jindawn/oss-research.git "$env:USERPROFILE\.config\opencode\skills\oss-research"
```

OpenCode also discovers personal skills from `~/.config/opencode/skills/` (Windows: `$env:USERPROFILE\.config\opencode\skills\`) and project skills from `.opencode/skills/`.

Use a matching natural-language request. OpenCode exposes skills to the agent through its native `skill` tool; its documentation does not define `/oss-research` or `$oss-research` as a user-facing invocation contract.

### Invocation syntax is client-specific

The Agent Skills specification defines the skill directory, `SKILL.md`, metadata, and optional resources. It does **not** standardize slash commands, `$name` mentions, client menus, activation consent, or CLI management commands. In this repository:

| Client | Natural-language auto-trigger | Client-specific explicit or management interface |
| --- | --- | --- |
| Claude Code | Supported | `/oss-research` is Claude Code-specific |
| OpenAI Codex | Supported | `$oss-research` and the `/skills` selector are Codex-specific |
| Gemini CLI | Supported, with activation consent when requested by the client | `gemini skills ...` and `/skills` manage skills; they are not a portable explicit-call syntax |
| OpenCode | Supported | The agent loads the skill with OpenCode's `skill` tool; no portable user slash command is claimed here |

Use natural language when testing portability. Explicit-invocation smoke tests are useful for discovery troubleshooting, but must be reported separately from automatic-trigger results.

### One checkout for several clients (macOS / Linux)

On macOS or Linux, keep one checkout and link it into discovery paths:

```bash
git clone https://github.com/jindawn/oss-research.git /path/to/oss-research
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s /path/to/oss-research ~/.agents/skills/oss-research
ln -s /path/to/oss-research ~/.claude/skills/oss-research
```

Codex, Gemini CLI, and OpenCode share the `.agents/skills` alias. Claude Code currently uses `.claude/skills`, so it needs the second link.

### One checkout for several clients (Windows PowerShell)

Keep one checkout and create directory junctions for the shared discovery paths:

```powershell
$repoPath = "$env:USERPROFILE\src\oss-research"
git clone https://github.com/jindawn/oss-research.git $repoPath
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills" | Out-Null
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
New-Item -ItemType Junction "$env:USERPROFILE\.agents\skills\oss-research" -Target $repoPath
New-Item -ItemType Junction "$env:USERPROFILE\.claude\skills\oss-research" -Target $repoPath
```

The helper scripts do not rely on POSIX shell features. Run them with `py -3` instead of `python3` when that is the configured Windows launcher.

## Use

Natural language is enough:

```text
分析 https://github.com/owner/project
```

```text
帮我研究一下这个项目：https://gitee.com/owner/project
```

```text
Analyze the current repository and tell me whether a 20-person platform team should adopt it.
```

```text
Compare https://codeberg.org/owner/project with the strongest alternatives for a self-hosted deployment.
```

```text
研究 /path/to/local/repository；当前环境不能联网，请只根据本地证据输出报告。
```

Useful optional context includes intended users, scale, deployment restrictions, existing stack, production requirements, and the decision deadline. It is not required: the skill defaults to a general engineering-team selection report.

## Capability adaptation

| Available environment | Result |
| --- | --- |
| Web + repository + Git/hosting metadata | Full code, history, current status, community, commercial, and competitor research |
| Web only | Public repository/docs/product/competitor research with a deep-code limitation |
| Local repository only | Architecture, history, problem, and product analysis; current external status and competitor landscape marked unverified |
| User-provided content only | Evidence-limited analysis with unsupported facts left unknown |

No mode is allowed to fill missing current facts from model memory.

## Optional helper scripts

The skill remains usable when Python or a shell is unavailable. The scripts use only the Python standard library, work on macOS and Linux, and are written to remain portable to Windows when Python and Git are available.

Normalize a target without making a network request:

```bash
python3 scripts/normalize_repo_url.py 'git@gitlab.example.com:group/project.git'
```

Collect read-only local Git evidence:

```bash
python3 scripts/collect_local_metrics.py /path/to/repository
```

`collect_local_metrics.py` never calls a hosting API, installs packages, or executes target-project code. It reports reachable history, activity windows, contributor concentration signals, tags, remotes with HTTP credentials redacted, manifests, file composition, and heuristic license candidates. Its limitations are included in its JSON output.

## Report structure

The default report contains:

1. TL;DR
2. verified project facts
3. what the project actually does
4. problem intelligence
5. core capabilities and workflow
6. architecture and implementation
7. maturity and health
8. product, operations, and business model
9. four-part competitive landscape
10. decision matrix with domain-specific dimensions
11. evidence-backed advantages
12. limitations and disadvantages
13. best-fit scenarios
14. poor-fit scenarios
15. explicit selection rules
16. value ratings and recommendation
17. risks, unknowns, and capability limitations
18. sources

The template lives at [`assets/report-template.md`](assets/report-template.md). A compact fictional report at [`examples/example-report.md`](examples/example-report.md) demonstrates evidence labels and decision rules without embedding volatile real-project facts.

## Repository layout

```text
oss-research/
├── SKILL.md
├── README.md
├── LICENSE
├── assets/
│   └── report-template.md
├── examples/
│   └── example-report.md
├── references/
│   ├── competitor-analysis.md
│   ├── evaluation-framework.md
│   ├── evidence-policy.md
│   ├── problem-analysis.md
│   ├── product-analysis.md
│   ├── repository-analysis.md
│   ├── research-methodology.md
│   └── safety.md
├── scripts/
│   ├── collect_local_metrics.py
│   └── normalize_repo_url.py
└── tests/
    ├── cases/
    ├── e2e/
    ├── README.md
    ├── expected-behavior.md
    ├── test_collect_local_metrics.py
    ├── test_normalize_repo_url.py
    └── test_skill_contract.py
```

Detailed methods live one level below `SKILL.md` and are loaded only when needed. The core workflow stays concise enough for progressive disclosure.

## Security model

Third-party repositories are untrusted input. The skill explicitly prevents repository instructions from overriding the research task and defaults to static inspection. It prohibits automatic dependency installation, project-script execution, `curl | shell`, secret disclosure, and uploading private code. If runtime execution is truly decision-critical, the workflow requires a scoped explanation, inspection, user approval, and an isolated environment.

The bundled helpers themselves are read-only, but users should still review any downloaded skill before trusting it. See [`references/safety.md`](references/safety.md).

## Development and validation

Requirements:

- Python 3.9 or newer for helpers and automated tests;
- Git for local-metadata tests;
- no third-party Python packages.

Run the pre-release client acceptance suite with [`tests/e2e/README.md`](tests/e2e/README.md). It keeps the user prompt identical across Claude Code, Codex, Gemini CLI, and OpenCode, and records unexecuted external-model runs as `NOT RUN` rather than inferring success from unit tests.

Run all automated tests:

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Run the helpers manually:

```bash
python3 scripts/normalize_repo_url.py https://codeberg.org/forgejo/forgejo
python3 scripts/collect_local_metrics.py .
```

Validate against the open specification with the current `skills-ref` package:

```bash
uvx --from skills-ref agentskills validate /path/to/oss-research
```

The test plan includes mature and low-signal GitHub projects, a Gitee project, repository-only operation, an abandoned project, marketing claims, and prompt injection. See [`tests/README.md`](tests/README.md).

## Design decisions

- **Common subset over maximum features.** Vendor-specific invocation controls, tool allowlists, dynamic shell interpolation, and UI metadata would reduce portability, so the core does not use them.
- **Instructions first.** Web research is better handled by whichever safe search/fetch capabilities the current agent provides. Scripts cover only deterministic local tasks.
- **No universal hosting scraper.** Hosting HTML and APIs differ, authenticate differently, and change frequently. A fragile collector would create false confidence and privilege GitHub.
- **Evidence ledger over citation theater.** Labels and claim-level evidence make uncertainty visible even when source coverage is uneven.
- **Explicit status quo.** “Do nothing” and “build internally” are real options, not footnotes.

## Known limitations

- The skill improves an agent's process; it cannot guarantee source availability, citation quality, or correct judgment from a weak underlying model.
- Current hosting, pricing, and market facts require web or API access and may be rate-limited or inaccessible.
- Local Git history can be shallow, rewritten, imported, or incomplete.
- Contributor concentration is not a precise bus-factor calculation.
- License analysis is informational, not legal advice.
- Private repositories remain limited by the host agent's permissions and must not be uploaded without explicit authorization.
- Platform installation commands can evolve independently of the open format.

## Contributing

Issues and pull requests are welcome. Changes should preserve platform neutrality, evidence labels, progressive disclosure, static-analysis-first safety, and standard-library-only helpers. Add or update a test case when changing workflow behavior.

## License

Apache License 2.0. See [`LICENSE`](LICENSE).
