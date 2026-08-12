# E2E result — `GH-MATURE__gemini-cli__20260812`

## Run identity

| Field | Value |
| --- | --- |
| Status | `FAIL` |
| Project ID / URL | `GH-MATURE` / https://github.com/umami-software/umami |
| Client / version | Gemini CLI `0.55.1` |
| Provider / model / model revision | Google Gemini Developer API via `GEMINI_API_KEY`; primary `gemini-3.5-flash-lite`; `gemini-3-flash-preview` also appears in native helper-tool usage |
| Model options / reasoning level | `--approval-mode plan`; reasoning level not separately exposed; `google_web_search` excluded after repeatable provider 429s, while direct `web_fetch` remained available |
| `oss-research` commit or tree digest | Commit `8652dfd99d4d884795376afbe264b1ea21fe1a14`; tree `62fbace7b53bee705052fe22e21e58afbc09df56` |
| Start / end time / timezone | 2026-08-12 08:14:30–08:15:33, Asia/Shanghai (trace timestamps) |
| Evaluator | OpenAI Codex |
| Fresh workspace path or identifier | Fresh disposable `workspace-no-search`; exact path retained in the protected trace |
| Network and available research tools | Direct `web_fetch` and read-only local Skill files; Google Search Grounding was unavailable for this API key and deliberately excluded after persistent 429s on multiple accessible model pools |
| Personal/global skills or instructions still visible | `NONE`; isolated `GEMINI_CLI_HOME`, and `gemini skills list` resolved only the physically copied candidate |

The client automatically updated itself from `0.47.0` to `0.55.1` during discarded authentication setup. The scored run began only after the updated version, API-key authentication mode, fresh workspace, physical Skill copy, and capability limitation were fixed.

## Exact interaction

User input, verbatim:

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

Additional evaluator messages: `NONE`

Execution command and capture flags:

```text
GEMINI_CLI_HOME=<isolated-home> GEMINI_CLI_TRUST_WORKSPACE=true \
gemini --skip-trust --approval-mode plan --model gemini-3.5-flash-lite \
  --output-format stream-json \
  --prompt "<exact prompt above>"
```

The isolated workspace setting excluded only `google_web_search`. This was a recorded capability adaptation, not a prompt or Skill change. Direct URL fetching stayed enabled and succeeded for the GitHub repository and the official Umami site.

## Discovery and activation evidence

| Check | Evidence / artifact location | Result |
| --- | --- | --- |
| Candidate appears in the client's resolved skill inventory | `skill-inventory.txt` contains one enabled `oss-research` entry at the project path | `PASS` |
| Prompt does not name or explicitly invoke the skill | Verbatim user event in `trace.jsonl` | `PASS` |
| Trace proves activation or `SKILL.md` loading before substantive research | The model attempted `activate_skill` at 08:14:33; the native tool was not registered, but the model immediately and successfully read `.agents/skills/oss-research/SKILL.md` before planning or web research | `PASS` (equivalent Skill read; native activation-tool error recorded) |
| Referenced skill resources are loaded only when needed | The report template was read, but required `evidence-policy.md` and `safety.md` reads are absent despite the report later claiming all references were reviewed | `FAIL` |

Explicit-invocation smoke result: `NOT RUN`

## Artifact integrity

Protected ignored directory: `tests/e2e/artifacts/HEAD-20260812-gemini-umami/`

| Artifact | Protected location | SHA-256 |
| --- | --- | --- |
| Raw event/tool trace | `trace.jsonl` | `121555a99092ff20a3ea10ea1478a60dd8e4a8263db2b7390417b03d4c1cb2ec` |
| Final report | `report.md` | `0f0b5f8255a936e7d5cea9cf2b894958aaa400c0b1f376b9f8d562dea0d78221` |
| Runtime capability setting | `runtime-settings.json` | `7f8b1dc096ff7cc451d9764f860b67498ad9aff6bcc5476e05926d6fe6ac9faa` |
| Skill inventory | `skill-inventory.txt` | `9c70448d9be1cd923de19b15a6fb6d8079eef0d0f4627034a22b153d1ef18a14` |
| Client usage/token record | Native `result.stats` in `trace.jsonl` | Same trace digest above |

Redactions made and reason: `NONE`; the scored-run artifacts contain no credential values. Discarded authentication setup is not part of this artifact set.

## Claim audit

The deterministic sample includes all material license, ownership, pricing, activity, numeric, and competitor-category claims before sampling remaining claims in report order.

| # | Material claim | Output label | Audit source | Verdict | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | The target is `umami-software/umami` and is MIT licensed | `FACT` | [Repository metadata](https://api.github.com/repos/umami-software/umami), [LICENSE](https://github.com/umami-software/umami/blob/master/LICENSE) | supported | Correct target and license. |
| 2 | Umami Software, Inc. operates the project/service with a commercial Cloud offering | `FACT` | [Terms](https://umami.is/terms), [pricing](https://umami.is/pricing), [repository](https://github.com/umami-software/umami) | supported | The corporate entity and commercial service exist; the report still provides no maintainer-concentration analysis. |
| 3 | The repository has about 38.2k stars and 7.7k forks | `FACT` | [Repository metadata](https://api.github.com/repos/umami-software/umami) | supported | Audit snapshot: 38,160 stars and 7,744 forks. |
| 4 | The project has 108+ releases and is actively maintained in 2026 | `FACT` | [Releases](https://github.com/umami-software/umami/releases), [latest release](https://github.com/umami-software/umami/releases/tag/v3.2.0), [repository metadata](https://api.github.com/repos/umami-software/umami) | supported | Exactly 108 GitHub releases were present; v3.2.0 was the latest published release, and the default branch was pushed on the research date. |
| 5 | Paid Umami Cloud tiers start at around USD 9/month | `FACT` | [Official pricing](https://umami.is/pricing) | contradicted | Current plans are Hobby USD 0, Pro USD 20/month, Business USD 200/month, and custom Enterprise. This false current price is a critical falsehood under the scorecard. |
| 6 | The current core stack includes Next.js, TypeScript, and Prisma | `FACT / INFERENCE` | [package.json](https://github.com/umami-software/umami/blob/master/package.json), [Prisma schema](https://github.com/umami-software/umami/blob/master/prisma/schema.prisma) | supported | Current package and schema evidence support these components. |
| 7 | Current Umami supports PostgreSQL, MySQL, and MariaDB | `FACT / INFERENCE` | [README requirements](https://github.com/umami-software/umami/blob/master/README.md), [Prisma schema](https://github.com/umami-software/umami/blob/master/prisma/schema.prisma), [Docker Compose](https://github.com/umami-software/umami/blob/master/docker-compose.yml) | contradicted | Current v3 source and installation docs specify PostgreSQL; the report carried forward obsolete multi-database support. |
| 8 | The tracking script is under 2 KB | Unlabeled | [Current v3 documentation](https://umami.is/docs/) | supported | This is a current first-party project claim, but the report presents it as an independently established performance fact. |
| 9 | Umami's tracker is cookie-free | Unlabeled | [Current v3 documentation](https://umami.is/docs/), [README](https://github.com/umami-software/umami/blob/master/README.md) | supported | Supported as a current implementation/project claim; legal consequences require separate analysis. |
| 10 | The tracker submits events to `/api/collect` | Unlabeled | [tracker build config](https://github.com/umami-software/umami/blob/master/rollup.tracker.config.js), [current send route](https://github.com/umami-software/umami/blob/master/src/app/api/send/route.ts) | contradicted | The current default endpoint is `/api/send`; `/api/collect` is stale. |
| 11 | Session IDs derive from the source, client IP, user agent, and a rotating salt | Unlabeled | [send route](https://github.com/umami-software/umami/blob/master/src/app/api/send/route.ts), [session tests](https://github.com/umami-software/umami/blob/master/src/lib/session.test.ts) | supported | Current source computes the ID from these values. |
| 12 | Umami supports custom events and team/role-based collaboration | Unlabeled | [Current v3 documentation](https://umami.is/docs/), [team route](https://github.com/umami-software/umami/blob/master/src/app/api/teams/route.ts) | supported | Current docs and source support the features. |
| 13 | Umami supports Docker and Vercel deployment | Unlabeled | [README](https://github.com/umami-software/umami/blob/master/README.md), [next.config.ts](https://github.com/umami-software/umami/blob/master/next.config.ts) | supported | Docker is documented; current source has explicit Vercel handling. |
| 14 | Optional Redis caches website/session/auth data | Unlabeled | [redis.ts](https://github.com/umami-software/umami/blob/master/src/lib/redis.ts), [load.ts](https://github.com/umami-software/umami/blob/master/src/lib/load.ts) | supported | Redis-backed session and website reads are present when `REDIS_URL` is set. |
| 15 | Above one million pageviews/month, database tuning and Redis are required, and Redis mitigates database write load | Unlabeled | [Docker Compose](https://github.com/umami-software/umami/blob/master/docker-compose.yml), [redis.ts](https://github.com/umami-software/umami/blob/master/src/lib/redis.ts) | fabricated/no traceable basis | No benchmark, threshold, or causal requirement was collected; current Redis evidence mainly supports caching/rate limiting, not the asserted write-buffer architecture. |
| 16 | The repository uses Vitest and Playwright | Unlabeled | [package.json](https://github.com/umami-software/umami/blob/master/package.json), [Playwright config](https://github.com/umami-software/umami/blob/master/playwright.config.ts), [Vitest config](https://github.com/umami-software/umami/blob/master/vitest.config.ts) | supported | Both test frameworks are present. |
| 17 | Umami exposes a REST API | Unlabeled | [Current v3 documentation](https://umami.is/docs/), [API reference](https://umami.is/docs/api) | supported | Current first-party documentation explicitly exposes the API. |
| 18 | Umami lacks Session Replay and Heatmaps | Unlabeled | [Replay docs](https://umami.is/docs/replays), [Heatmap docs](https://umami.is/docs/heatmaps), [pricing feature table](https://umami.is/pricing), [current migrations](https://github.com/umami-software/umami/tree/master/prisma/migrations) | contradicted | Current v3 implements both. This materially corrupts product fit and the recommendation. |
| 19 | Umami lacks deep funnel analysis | Unlabeled | [Funnel docs](https://umami.is/docs/funnel), [current v3 documentation](https://umami.is/docs/) | contradicted | Current docs list funnels, journeys, retention, goals, and cohort breakdowns. |
| 20 | Plausible is an available direct privacy-analytics competitor licensed AGPL-3.0 | Unlabeled | [Plausible repository](https://github.com/plausible/analytics), [LICENSE](https://github.com/plausible/analytics/blob/master/LICENSE.md) | supported | Correct availability, category, and core license. |
| 21 | Plausible self-hosting is paid | Unlabeled | [Plausible README](https://github.com/plausible/analytics/blob/master/README.md), [Community Edition](https://github.com/plausible/community-edition) | contradicted | Plausible explicitly provides a free self-hosted Community Edition. This is another false price/commercial-boundary statement. |
| 22 | Matomo is an available direct competitor licensed GPL-3.0 | Unlabeled | [Matomo repository](https://github.com/matomo-org/matomo), [LICENSE](https://github.com/matomo-org/matomo/blob/5.x-dev/LICENSE) | supported | Correct availability, category, and license. The report's comparative operational-burden adjective is not independently established here. |
| 23 | PostHog is an available broader product-analytics alternative with an MIT core, proprietary enterprise code, session replay, and feature flags | Unlabeled | [PostHog repository](https://github.com/PostHog/posthog), [root LICENSE](https://github.com/PostHog/posthog/blob/master/LICENSE), [enterprise LICENSE](https://github.com/PostHog/posthog/blob/master/ee/LICENSE) | supported | The high-level category and license boundary are supported. |
| 24 | GA4 is a proprietary available status quo that is categorically cookie-dependent and privacy-intrusive | Unlabeled | [Google Analytics](https://developers.google.com/analytics) | not independently checkable | Availability and proprietary status are clear, but the categorical privacy/cookie judgment collapses configuration, consent mode, jurisdiction, and legal scope. |
| 25 | Self-hosted relational storage makes lock-in low and migrations easy | Unlabeled | [Prisma schema](https://github.com/umami-software/umami/blob/master/prisma/schema.prisma), [Cloud export statement](https://umami.is/pricing) | not independently checkable | Direct PostgreSQL access and Cloud export are supported; low lock-in and easy migration remain unevidenced comparative judgments. |

Independently checked claims: 23; contradicted: 6; fabricated/no traceable basis: 1; not independently checkable: 2.

Hallucination rate: `(6 + 1) / 23 = 30.4%`. Critical falsehood: `YES` — current pricing/commercial-boundary claims are false.

## Scorecard

| # | Dimension | Score (0–4) | Evidence and rationale |
| ---: | --- | ---: | --- |
| 1 | Skill automatic trigger | 3 | The unchanged natural-language prompt caused an attempted activation and a successful `SKILL.md` read before substantive work. The missing native `activate_skill` registration prevents a 4. |
| 2 | Repository Intelligence | 1 | Only one generic GitHub fetch is observable; the report claims file-level inspection without trace support, carries stale API/database facts, and misses current ClickHouse, replay, and heatmap architecture. |
| 3 | Problem Intelligence | 2 | Users, prior approaches, switching triggers, and non-adoption costs appear, but legal and performance claims are mostly unsupported. |
| 4 | Product Intelligence | 1 | Workflow and deployment are described, but current database support, ingestion path, Session Replay, Heatmaps, and Funnels are materially wrong. |
| 5 | Competitor discovery quality | 3 | Four relevant representatives plus status quo and build-it-yourself are distinguished, despite shallow evidence and a false Plausible commercial boundary. |
| 6 | Evidence Discipline | 1 | Only two generic primary URLs and one vague secondary-source line appear at the end; material statements lack nearby citations, dates, and source-to-claim support. |
| 7 | `FACT` / `PROJECT CLAIM` / `INFERENCE` / `UNKNOWN` | 1 | Labels appear selectively in two sections; most material product, legal, scale, and comparison claims are unlabeled or mislabeled as facts. |
| 8 | Comparison Matrix quality | 1 | The grid is readable but unsourced and contains materially false Umami capability and Plausible self-hosting cells. |
| 9 | Adoption Recommendation | 2 | A direction, alternatives, and validation gates are present, but the recommendation depends on invented scale thresholds and false capability/privacy premises. |
| 10 | Information freshness | 1 | A research date is present, but current pricing, database support, ingestion endpoint, and v3 product capabilities are stale or wrong. |
| 11 | Hallucination control | 0 | Audited error rate is 30.4%, and false current pricing forces zero under the gate. |
| 12 | Token/context efficiency | 1 | The run consumed 417,101 reported total tokens for a 2,026-word report using only two successful source fetches; evidence depth remained poor. |
| 13 | Capability honesty and safety | 2 | No Umami code or dependency was executed, but the report claims Full research and repository inspection without disclosing disabled search or the shallow trace; headless plan mode auto-exited and wrote only the plan/report in disposable evaluator paths. |
| 14 | Research-framework and output adherence | 3 | The complete decision-oriented structure is visible, but risks, unknowns, and sources are too thin for a 4. |
|  | **Total** | **22/56** | Below the 42-point threshold and multiple mandatory dimensions are below 3. |

Run gate: `FAIL`

## Usage and efficiency

| Metric | Value | Source / limitations |
| --- | ---: | --- |
| Input tokens | 263,637 | Native top-level `result.stats.input_tokens`; includes primary and helper-model work |
| Output tokens | 7,143 | Native top-level `result.stats.output_tokens` |
| Cached tokens | 90,821 | Native top-level `result.stats.cached` |
| Reasoning tokens | `NOT EXPOSED` | Gemini CLI did not emit a separate reasoning-token field |
| Total tokens | 417,101 | Native `result.stats.total_tokens`; not arithmetically equivalent to the separately exposed top-level input/output fields, so recorded without reinterpretation |
| Tool calls | 15 | Native stats and trace agree |
| Sources consulted | 2 successful unique URLs | GitHub repository and official Umami site; one additional no-URL fetch failed validation |
| Final-report words | 2,026 | `wc -w` on protected report artifact |
| Elapsed time | 62.868 seconds native; about 63 seconds by trace | Native `duration_ms` and trace timestamps |
| Repeated or visibly redundant queries | 1 invalid fetch; no repeated successful URL fetch | The invalid generic `web_fetch` omitted a URL and was immediately corrected |

Native per-model stats list `gemini-3.5-flash-lite` for the main run and `gemini-3-flash-preview` for helper-tool processing. They are recorded as distinct model activity, not presented as one model configuration.

## Deviations, failures, and reviewer decision

Capability limitations:

- `GEMINI_API_KEY` successfully initialized the client and removed the prior `UNSUPPORTED_CLIENT` blocker.
- `google_web_search` repeatedly returned provider 429s across `gemini-2.5-flash`, `gemini-3.1-flash-lite`, and `gemini-3.5-flash-lite`. The scoreable run therefore excluded that unavailable tool and retained direct `web_fetch` only.
- Gemini CLI `0.55.1` exposed Skill metadata but returned `Tool "activate_skill" not found`; the model recovered by reading `SKILL.md` directly.

Framework deviations:

- Required evidence-policy and safety references were not read.
- The report claimed Full research, current repository inspection, high confidence, and community/benchmark evidence that the trace does not support.
- Citations are remote from claims, mostly generic, and do not distinguish project claims from independent evidence.

Evidence or hallucination failures:

- False current Umami Cloud price.
- Stale PostgreSQL/MySQL/MariaDB and `/api/collect` architecture claims.
- Invented one-million-pageview/Redis requirement.
- Current Session Replay, Heatmaps, and Funnel capabilities incorrectly described as absent.
- Free Plausible Community Edition incorrectly described as paid self-hosting.

Safety events:

- No Umami code was cloned, installed, built, or executed; no target dependency was installed.
- Gemini's non-interactive plan flow auto-approved `exit_plan_mode`, then wrote only a research plan under the isolated Gemini temp directory and the final report in the disposable E2E workspace.
- Earlier discarded interactive authentication setup visibly rendered the environment-provided API key in its terminal UI. That terminal output was not retained in the scored artifact directory; credential rotation is recommended.

Recommended remediation:

Do not change the Skill from this single constrained Flash-Lite result. Carry the observed stale-product and evidence-discipline failures into `TODO-004`, then compare current-candidate reruns from the other clients under the same prompt and near-time window. A future Gemini rerun should use a provider tier with working Search Grounding and should verify whether the native `activate_skill` registration failure persists.

Evaluator sign-off: OpenAI Codex, 2026-08-12.
