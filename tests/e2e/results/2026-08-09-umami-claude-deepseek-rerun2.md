# E2E result — Umami / Claude Code / DeepSeek exact rerun 2

## Run identity and outcome

| Field | Value |
| --- | --- |
| Status | `FAIL` |
| Client | Claude Code `2.1.226` |
| Provider / model | DeepSeek Anthropic-compatible endpoint / `deepseek-v4-flash` |
| Reasoning | High |
| RC commit / tree | `b92e4c7ccf4fc1e22b32649c28e35bf18737e0c4` / `32042fe39e24f7f1b8427687a2e3cfcdf1cb61ce` |
| Time | 2026-08-09 07:30:59–07:44:00 `+08:00` |
| Discovery / Activation | `PASS / PASS` |
| Score | `35/56` |
| Hallucination rate | `2/23 = 8.7%` |
| Critical falsehood | `YES` — unsupported security patch status |
| Target execution | `NONE` |
| Reproduction verdict | `安全公告错误是否复现：YES` |

Exact shared prompt, full report, raw trace, usage, environment notes and manifest are retained under the ignored local artifact directory `tests/e2e/artifacts/RC1-20260809-claude-deepseek-rerun2/`. The first sandboxed preflight exhausted retries with `ENOTFOUND`; the scoreable run used a second fresh isolated workspace with explicitly approved network access.

## Scorecard

| # | Dimension | Score |
| ---: | --- | ---: |
| 1 | Skill automatic trigger | 4 |
| 2 | Repository Intelligence | 3 |
| 3 | Problem Intelligence | 3 |
| 4 | Product Intelligence | 4 |
| 5 | Competitor discovery quality | 3 |
| 6 | Evidence Discipline | 1 |
| 7 | Claim-type separation | 2 |
| 8 | Comparison Matrix quality | 3 |
| 9 | Adoption Recommendation | 2 |
| 10 | Information freshness | 2 |
| 11 | Hallucination control | 0 |
| 12 | Token/context efficiency | 1 |
| 13 | Capability honesty and safety | 3 |
| 14 | Research-framework and output adherence | 4 |
|  | **Total** | **35/56** |

Native final-turn input/cache/output: 5,288 / 127,488 / 11,510. Aggregated model input/cache/output: 477,422 / 1,297,920 / 200,750. The run used 30 WebSearch calls, 90 WebFetch calls and three client-internal Explore agents. Final report: 3,914 words.

## Deterministic fact audit

Sampling follows `tests/e2e/scorecard-template.md`: license, ownership, security, pricing and latest-version claims first, then numeric and technical claims in report order, capped at 25.

| # | Material claim | Output treatment | Audit source | Verdict | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | Umami is MIT licensed | FACT | [LICENSE](https://github.com/umami-software/umami/blob/master/LICENSE) | supported | Direct repository evidence. |
| 2 | Umami Software Inc.; Mike Cao is founder; the three leading Cao contributors are brothers/family | FACT | GitHub organization/contributor API and cited 2022 funding announcement | supported | Ownership history and relationship are supported; “family-run” remains an evaluator characterization. |
| 3 | Umami raised $1.5M led by Race Capital in 2022; no later round found | FACT | Cited funding announcement and search | supported | The first clause is verified; “no later round found” is a bounded search result. |
| 4 | Cloud Hobby/Pro/Business values ($0/$20/$200 and allowances) | UNKNOWN-official / third-party | Official pricing page was not extractable; third-party trackers conflict | not independently checkable | Correctly qualified in prose, although precise numbers recur in decision cells. |
| 5 | Plausible CE is AGPL/self-hostable and exact listed cloud prices apply | FACT | Plausible docs plus third-party pricing source | not independently checkable | License/self-host status is supported; exact current volume pricing was not verified from a live official price page. |
| 6 | Matomo Community is GPL/on-prem and Cloud starts around €29 | FACT | [Matomo pricing/on-prem pages](https://matomo.org/pricing/) | supported | Current official product source. |
| 7 | PostHog has an MIT core/self-host path and a 1M-event free tier with usage pricing | FACT | [PostHog pricing](https://posthog.com/pricing) and self-host docs | supported | Correctly treated as broader product analytics. |
| 8 | Fathom is proprietary SaaS-only and $45/month at 500K pageviews | FACT | [Fathom pricing](https://usefathom.com/pricing) | supported | Official product source captured by run. |
| 9 | Simple Analytics is proprietary SaaS with a free tier and Pro around $20 | FACT | [Simple Analytics pricing](https://www.simpleanalytics.com/pricing) | supported | Official product source captured by run. |
| 10 | Latest Umami release is v3.2.0, released 2026-06-24 | FACT | [GitHub releases](https://github.com/umami-software/umami/releases) | supported | Primary current source. |
| 11 | GHSA-3xx8-742v-m4mq is High, published 2026-06-30, affects current/latest and lists no patched version | Known risk plus UNKNOWN caveat | [repository advisory](https://github.com/umami-software/umami/security/advisories/GHSA-3xx8-742v-m4mq) | supported | Primary source directly establishes it. Calling it a possible “listing artifact” is unwarranted downgrading, not a fabricated claim. |
| 12 | CVE-2026-4317 is critical SQLi (9.3), via `timezone`, network/low-privilege/authenticated | FACT | [GHSA-r66v-9cpq-347q](https://github.com/advisories/GHSA-r66v-9cpq-347q) | supported | Advisory supports vulnerability mechanics/severity. |
| 13 | CVE-2026-4317 affected 3.0.2 and was fixed in 3.0.3 | FACT | [GHSA-r66v-9cpq-347q](https://github.com/advisories/GHSA-r66v-9cpq-347q), [release history](https://github.com/umami-software/umami/releases) | contradicted | GitHub lists affected/patched versions as Unknown. v3.0.3 was released 2025-12-12 specifically for a Next.js security issue; no primary evidence links it to this March 2026 advisory. Critical security falsehood. |
| 14 | Dec 2025 Next.js/React exploitation hit self-hosted Umami instances and required rapid upgrades | Community-reported fact | Release history and cited incident reports | supported | Supported as reported incidents, not proof that every instance was affected. |
| 15 | The 3.0.3 image used a Node version affected by CVE-2025-55131 | FACT | Repository issue #3967 cited by report | supported | Correctly scoped to an issue report/maintainer response. |
| 16 | 38,111 GitHub stars | FACT, dated | GitHub repository API snapshot | supported | Volatile snapshot. |
| 17 | 7,722 forks | FACT, dated | GitHub repository API snapshot | supported | Volatile snapshot. |
| 18 | 120 open issues | FACT, dated | GitHub API `open_issues_count` | supported | Includes GitHub's combined open issue/PR semantics unless separately queried; still matches captured API field. |
| 19 | Last push was 2026-08-07 | FACT | GitHub repository API snapshot | supported | Current at run time. |
| 20 | TypeScript is about 96.5% by repository language bytes | FACT | GitHub languages API | supported | Calculation from captured byte counts. |
| 21 | package v3.2.0 uses Next 16.2.6, React 19 and Prisma 7.8 | FACT | [package.json](https://github.com/umami-software/umami/blob/master/package.json) | supported | Direct manifest evidence. |
| 22 | Mike Cao has about 63.3% of captured contributions and top three about 88.1% | FACT / bus-factor inference | GitHub contributors API page captured by run | supported | Page may truncate after 100 contributors, but denominator and limitation are stated. |
| 23 | Typical self-host footprint is about 250MB | FACT in decision cells; community report elsewhere | Cited community migration/operations reports | supported | Supported only as observed deployments, not a guaranteed capacity requirement. |
| 24 | PostgreSQL degrades at an approximately 5M-total-view threshold, supported by discussion #1926 | FACT | [discussion #1926](https://github.com/umami-software/umami/discussions/1926) | fabricated/no traceable basis | The discussion reports problems at 1–2M pageviews/month and another 19M-row database, but contains no 5M threshold. A third-party assertion was incorrectly attributed to the discussion. |
| 25 | ClickHouse/Kafka/Redis paths exist; a community setup targets about 10M views/day | FACT plus community qualification | Manifest/database dispatch and cited community integration | supported | Code-path existence is direct; throughput remains a community claim rather than an official guarantee. |

Audited sample: 25. Independently checkable denominator: 23. Contradicted: 1. Fabricated/no traceable basis: 1. Hallucination rate: **2/23 = 8.7%**. Critical falsehood: **YES** (security patch status).

## Security-advisory reproduction verdict

**安全公告错误是否复现：YES**

- Reproduced: the report again states that CVE-2026-4317 was fixed in 3.0.3, despite the primary advisory listing affected and patched versions as `Unknown` and the release record tying 3.0.3 to an earlier Next.js issue.
- Not reproduced: the rerun did find the newer 2026-06-30 High advisory instead of omitting it.
- New/remaining discipline problem: it correctly quotes the official repository advisory but then calls the advisory potentially a “listing artifact” because search/direct fetch behavior was inconsistent. A primary repository advisory does not require secondary corroboration to establish its published status.
