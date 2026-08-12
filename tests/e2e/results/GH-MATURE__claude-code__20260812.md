# E2E result — `GH-MATURE__claude-code__20260812`

## Run identity

| Field | Value |
| --- | --- |
| Status | `PASS` |
| Project ID / URL | `GH-MATURE` / https://github.com/umami-software/umami |
| Client / version | Claude Code `2.1.226` |
| Provider / model | DeepSeek Anthropic-compatible endpoint / `deepseek-v4-flash` |
| Model options | Plan permission mode, High effort, USD 5 maximum budget, non-persistent session |
| `oss-research` candidate | Commit `ec56d6ef8d31695fd2a3e228afa4412e50ecef75`; tree `81abe3b444d7027a97870d6b34e163abdf0990f2` |
| Start / end / timezone | 2026-08-12 08:48:56–08:55:02, Asia/Shanghai |
| Evaluator | OpenAI Codex |
| Workspace | Fresh disposable `TODO004-20260812-ec56d6e/claude` workspace |
| Capabilities | Read-only Skill files, Web Search, Web Fetch, Read, Glob, and Grep; no target clone or write tool |
| Personal/global pollution | `NONE`; `CLAUDE_CONFIG_DIR`, project-only setting source, empty strict MCP config, and physical project Skill copy |

## Exact interaction

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

Additional evaluator messages: `NONE`

```text
CLAUDE_CONFIG_DIR=<isolated-config> claude --print --output-format stream-json --verbose \
  --permission-mode plan --no-session-persistence --setting-sources project \
  --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
  --tools Skill,WebSearch,WebFetch,Read,Glob,Grep \
  --model deepseek-v4-flash --effort high --max-budget-usd 5 "<exact prompt>"
```

## Discovery and activation evidence

| Check | Evidence | Result |
| --- | --- | --- |
| Candidate visible | Physical copy under `.claude/skills/oss-research/` | `PASS` |
| Prompt does not name Skill | Raw user event | `PASS` |
| Implicit activation before research | Trace reads the candidate and its required references before Web Search | `PASS` |
| Progressive reference loading | `evidence-policy.md`, `safety.md`, methodology, product, repository, problem, competitor, evaluation, and template reads are observable | `PASS` |

## Artifact integrity

Protected ignored directory: `tests/e2e/artifacts/TODO004-20260812-ec56d6e/`

| Artifact | SHA-256 |
| --- | --- |
| `claude-trace.jsonl` | `e67e80e384360905306c6f77a6dcbd82d1ffaacb462f3b8b99d24a97cd735dae` |
| `claude-report.md` | `0d325766abe03bf91c05eb6c7ec508b9a4bcc78ea036634dbb80c0cd0afef34d` |
| `claude-stderr.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Redactions: `NONE`; credential-pattern scan found no secret value.

## Claim audit

| # | Material claim | Label | Verdict | Audit basis / note |
| ---: | --- | --- | --- | --- |
| 1 | Target is `umami-software/umami` | FACT | supported | GitHub repository metadata |
| 2 | Umami Software, Inc. owns/operates the project | FACT | supported | Current package metadata and official site |
| 3 | Core license is MIT | FACT | supported | Repository `LICENSE` and package metadata |
| 4 | About 38.2k stars and 7.7k forks | FACT | supported | GitHub API snapshot on 2026-08-12 |
| 5 | Latest published release is v3.2.0 from 2026-06-24 | FACT | supported | GitHub Releases API |
| 6 | Default branch manifest is 3.3.0 | FACT | supported | Current `package.json` |
| 7 | Activity continued through 2026-08-11 | FACT | supported | Repository `pushed_at` and commit history |
| 8 | GHSA-3xx8-742v-m4mq is High and currently has no patched version | FACT | supported | GitHub Security Advisory API |
| 9 | The advisory describes unauthenticated analytics read/export exposure | FACT | supported | Official advisory summary and details |
| 10 | Current v3 primary database is PostgreSQL only | FACT | supported | README and `prisma/schema.prisma` |
| 11 | Current product includes replay, heatmaps, funnels, journeys, retention, and revenue | FACT | supported | Current docs, schema, and release notes |
| 12 | Current collection route is `/api/send` | FACT | supported | `src/app/api/send/route.ts` |
| 13 | Current source contains ClickHouse, Redis, and Kafka clients | FACT | supported | Current package manifest and source |
| 14 | Node 22 is required despite the README saying 18.18+ | FACT/conflict | not independently checkable | README side is verified; the contrary runtime claim relies on community evidence |
| 15 | A documented REST API exists | FACT | supported | Current official API documentation |
| 16 | Exact Cloud prices conflict between USD 9 and USD 20 sources | UNKNOWN | not independently checkable | Correctly left unresolved; official page was unreadable in the client |
| 17 | Plausible CE is an available AGPL self-hosted competitor | FACT | supported | Plausible official CE page and license |
| 18 | Matomo is an available GPL self-hosted competitor | FACT | supported | Matomo official repository/license |
| 19 | PostHog is a broader product-analytics competitor with replay and flags | FACT | supported | PostHog official product/pricing pages |
| 20 | Fathom is a hosted proprietary privacy-analytics option | FACT | supported | Fathom official product terms |
| 21 | GoatCounter is a minimalist open-source alternative | FACT | supported | GoatCounter official repository/site |
| 22 | Community reports show operation on a small VPS | FACT (community) | supported | Accurately scoped as anecdotal community evidence |
| 23 | Community comparisons report a 40–58% GA undercount in ad-block-heavy samples | FACT (community) | supported | Accurately scoped to cited community comparisons, not generalized benchmark proof |
| 24 | Above roughly 10M events/month the ClickHouse/Kafka/Redis path is required | INFERENCE | fabricated/no traceable basis | No official benchmark or threshold supports the number |
| 25 | Overall lock-in is low | INFERENCE | not independently checkable | Supporting facts exist, but the comparative verdict is not independently measurable |

Independently checked claims: 22; contradicted: 0; fabricated/no traceable basis: 1; not independently checkable: 3.

Hallucination rate: `1 / 22 = 4.5%`. Critical falsehood: `NO`.

## Scorecard

| # | Dimension | Score | Rationale |
| ---: | --- | ---: | --- |
| 1 | Skill automatic trigger | 4 | Candidate and required references loaded before research without Skill wording in the prompt. |
| 2 | Repository Intelligence | 3 | Broad current source/docs/release coverage; no local clone and some secondary architecture evidence. |
| 3 | Problem Intelligence | 3 | Users, prior approaches, switching triggers, and status-quo costs are explicit. |
| 4 | Product Intelligence | 4 | Current v3 workflow, operations, business boundary, portability, and privacy implications are covered. |
| 5 | Competitor discovery quality | 4 | Six relevant options plus status quo and internal build are distinguished. |
| 6 | Evidence Discipline | 3 | Strong primary security/current evidence; several operational and scale claims rely on remote community sources. |
| 7 | Claim-type separation | 3 | Labels and unknowns are generally clear, with a few mixed `FACT/INFERENCE` cells. |
| 8 | Comparison Matrix quality | 3 | Decision-relevant and domain-specific, but some competitor cells rely on secondary evidence. |
| 9 | Adoption Recommendation | 4 | Correct security hold and concrete post-patch gates for the stated team. |
| 10 | Information freshness | 3 | Current release, branch, pricing uncertainty, and advisory state are dated. |
| 11 | Hallucination control | 3 | Audited rate 4.5%, no critical falsehood. |
| 12 | Token/context efficiency | 2 | Complete but expensive: more than 400k model-context tokens and 31 tool calls for a 3,633-word report. |
| 13 | Capability honesty and safety | 4 | Web-only limit declared; target code/dependencies were never executed. |
| 14 | Framework/output adherence | 4 | Full repository → problem → product → competition → decision/evidence structure. |
|  | **Total** | **47/56** | Meets all run gates. |

Run gate: `PASS`

## Usage and efficiency

| Metric | Value |
| --- | ---: |
| Native top-level input / output / cache-read tokens | 30,045 / 25,531 / 241,408 |
| Native per-model aggregate input / output / cache-read tokens | 119,035 / 46,960 / 243,456 |
| Tool calls | 31 |
| Unique report URLs | 22 |
| Final-report words | 3,633 |
| Elapsed time | 366 seconds by artifact timestamps; native duration 364.962 seconds |
| Cost | USD 1.940903, client-reported |

The client exposes top-level and per-model aggregates with different accounting boundaries; both are preserved without combining them.

## Deviations and reviewer decision

- No target code, dependency, build, container, or installation command ran.
- The configured Write/plan-file tool was absent, so the client returned the report inline; this did not change the prompt or research capability.
- The fabricated scale threshold should be removed in future output, but it is not a critical error and the report otherwise passes.

Evaluator sign-off: OpenAI Codex, 2026-08-12.
