# TODO-111 controlled Codex context experiment — `GH-MATURE`

## Decision

`FAIL` — do not retain the candidate Skill change.

The optimized run preserved or improved report quality, Evidence Discipline, and hallucination control, but native input tokens increased by 72.0%. The candidate change was fully reverted, so the tracked Skill remains byte-identical to the baseline.

## Controlled identity

| Field | Baseline | Optimized |
| --- | --- | --- |
| Client | Codex CLI `0.147.0` | Same |
| Provider / model | ChatGPT-authenticated Codex / `gpt-5.6-sol` | Same |
| Reasoning | `high` | Same |
| Prompt | Exact shared Umami production-adoption prompt | Same |
| Workspace | Fresh disposable physical project-Skill copy | Fresh disposable physical project-Skill copy |
| Sandbox | Read-only, ephemeral, Web Search enabled, user config ignored | Same |
| Base commit / tree | `5f7698775b0811057e3f720d63a5803b52d3e324` / `b62593c7deb964c7078a7eea8b4b409b3847aa62` | Uncommitted candidate based on the same commit/tree |
| Skill SHA-256 | `836fba1bd9fd83ed346abb779488e2c845714d3943cbc5a1c04b82cb20e91408` | `5bfec34700920e078be32597552f2c792570e02c8ce86ed33a199dc55b25d556` |
| Target execution | None | None |

Exact prompt:

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

The candidate added platform-neutral progressive reference routing, an eight-claim question queue, canonical source-register guidance, three collection rounds, a starting search/read budget, guessed-path stopping, competitor depth limits, and pre-draft ledger compression. It added no platform Tool name or runtime dependency.

## Activation and trace observations

Both runs implicitly selected the project-local Skill before research and read `evidence-policy.md` plus `safety.md` before Web Search.

| Observation | Baseline | Optimized |
| --- | ---: | ---: |
| Skill/reference/template reads | 10 | 7 |
| Web Search/page actions | 20 | 29 |
| Final report words | 1,864 | 1,682 |
| Full upfront resource loading | Yes | No; resources were routed by stage |
| Methodology/problem references loaded | Yes | No |
| Report template loaded | Before research | At drafting stage |

Progressive disclosure worked mechanically, but the model spent the saved context on nine additional Web actions, including more product, competitor, IAM, and scale checks. The starting budget was treated as soft guidance and exceeded for perceived recommendation-critical gaps. The net context cost therefore increased.

## Native token comparison

| Metric | Baseline | Optimized | Delta |
| --- | ---: | ---: | ---: |
| Input tokens | 2,114,587 | 3,636,302 | +1,521,715 (+72.0%) |
| Cached input tokens | 1,935,616 | 3,408,640 | +1,473,024 (+76.1%) |
| Output tokens | 9,630 | 12,038 | +2,408 (+25.0%) |
| Reasoning output tokens | 3,483 | 5,358 | +1,875 (+53.8%) |
| Web actions | 20 | 29 | +9 (+45.0%) |
| Report words | 1,864 | 1,682 | -182 (-9.8%) |

The baseline itself is expensive, but the acceptance requirement is a reduction without quality loss. This candidate fails that requirement decisively.

## Baseline fact audit

| # | Material claim | Verdict | Audit note |
| ---: | --- | --- | --- |
| 1 | Target is `umami-software/umami` | supported | Current GitHub repository metadata. |
| 2 | Umami Software, Inc. owns/operates the project | supported | Current package metadata and official site. |
| 3 | Core license is MIT | supported | Repository license and package metadata. |
| 4 | GHSA-3xx8-742v-m4mq is High, affects current versions, and lists no patch | supported | Current GitHub Security Advisory fields. |
| 5 | v3.3.0 was released 2026-08-12 with 2FA, identity stitching, and security/performance work | supported | Official v3.3.0 release. |
| 6 | The v3.3.0 tag has an explicit share-token type check, but the advisory does not certify it as patched | supported | Tagged `auth.ts` and advisory `patched_versions: none`; correctly treated as `UNKNOWN`. |
| 7 | Current Cloud plans include Hobby, Pro, and Enterprise | not independently checkable | Current accessible subscription docs establish Pro/Enterprise; the dynamic pricing page did not expose the complete plan list. |
| 8 | Repository has about 38.2k stars and 7.7k forks | supported | GitHub API snapshot on 2026-08-12. |
| 9 | Repository has exactly 6,731 commits | not independently checkable | The audit did not reconstruct the mutable paginated commit count. |
| 10 | Latest visible repository activity was 2026-08-05 | contradicted | GitHub records pushes on 2026-08-12; the run observed a stale/racing page snapshot. |
| 11 | Stack includes TypeScript, Next.js, React, Prisma, PostgreSQL, Redis, ClickHouse, and Kafka | supported | Current manifest and Prisma schema. |
| 12 | Collection uses `/api/send` and persists session/event data | supported | Current route and schema. |
| 13 | Current product includes funnels, retention, attribution, revenue, Web Vitals, heatmaps, and replay | supported | Current official documentation and schema. |
| 14 | Redis is optional, caches lookups/sessions, supports multiple instances, and falls back to database/JWT behavior | supported | Current Redis documentation. |
| 15 | Reference Compose topology is one Umami service plus PostgreSQL and health checks | supported | Current Compose file. |
| 16 | Team Owner, Manager, Member, and View Only roles exist | supported | Current teams documentation. |
| 17 | Major v3 releases appeared in April, June, and August 2026 | supported | Official release API. |
| 18 | Umami claims cookie-free/no-personal-data/GDPR-CCPA compliance | supported | Correctly labeled official project claim. |
| 19 | Session/replay data can include location, distinct IDs, URLs/properties, and moderately masked page interaction | supported | Current schema and replay documentation. |
| 20 | No repository `SECURITY.md` was found | supported | Root and `.github` content probes return absent. |
| 21 | Visible CI runs Node 22 unit tests and build but not Playwright E2E | supported | Current workflow and package scripts. |
| 22 | Plausible is a current privacy-analytics alternative with AGPL Community Edition | supported | Plausible official self-hosting page and CE repository. |
| 23 | Matomo is a current mature self-hosted GA-style alternative | supported | Matomo official on-premise and requirements pages. |
| 24 | PostHog Cloud is a broader product-analytics alternative and OSS self-hosting is positioned as hobby/unsupported | supported | Current PostHog official documentation. |
| 25 | GA4 is a managed alternative with BigQuery raw-event export | supported | Current Google Analytics developer documentation. |

Independently checked: 23; contradicted: 1; fabricated/no traceable basis: 0; not independently checkable: 2.

Baseline hallucination rate: `1 / 23 = 4.3%`. Critical falsehood: `NO`.

## Optimized fact audit

| # | Material claim | Verdict | Audit note |
| ---: | --- | --- | --- |
| 1 | Target is `umami-software/umami` | supported | Current GitHub repository metadata. |
| 2 | Umami Software, Inc. owns/operates the project | supported | Current package metadata. |
| 3 | Core license is MIT and permits commercial use subject to notice preservation | supported | Repository license. |
| 4 | GHSA-3xx8-742v-m4mq is High, affects current versions, and lists no patch | supported | Current advisory fields. |
| 5 | Latest release is v3.3.0 from 2026-08-12 | supported | Official release API. |
| 6 | Repository has about 38.2k stars and 7.7k forks | supported | GitHub API snapshot. |
| 7 | Repository has exactly 6,731 commits | not independently checkable | Mutable paginated count was not reconstructed. |
| 8 | Free self-hosting plus Cloud Pro/Enterprise offerings exist | supported | MIT repository and current Cloud subscription docs. |
| 9 | Tagged/current `auth.ts` contains the expected share-token type check while advisory patch status remains unconfirmed | supported | v3.3.0/master file and advisory fields; report preserves the distinction. |
| 10 | Current stack includes TypeScript, Next.js, React, Prisma, PostgreSQL, Redis, ClickHouse, and Kafka | supported | Current manifest and Prisma schema. |
| 11 | Normal Compose deployment is a Node application plus PostgreSQL | supported | Current Compose file. |
| 12 | Current product includes events/properties, funnels, journeys, retention, revenue, Web Vitals, teams, boards, heatmaps, and replay | supported | Current official docs/schema. |
| 13 | Umami makes a no-personal-data/GDPR-CCPA project claim | supported | Correctly labeled official claim. |
| 14 | Replay defaults to moderate masking and the data model permits location, identifiers, URLs, and arbitrary properties | supported | Current replay docs and schema. |
| 15 | v3.1, v3.2, and v3.3 shipped in April, June, and August 2026 | supported | Official releases. |
| 16 | Core work/release authority is concentrated around two named maintainers | not independently checkable | Contributor credits exist, but the audit did not calculate an authority/contribution distribution. |
| 17 | Visible CI runs unit tests/build but not Playwright, lint, or a visible security scan | supported | Current CI workflow and package scripts. |
| 18 | Redis is optional and supports caching and shared sessions across multiple instances | supported | Current Redis documentation. |
| 19 | README says Node 18.18+ while v3.1 release requires Node 22 | supported | Current README and official v3.1 release notes. |
| 20 | v3 uses PostgreSQL and dropped the prior MySQL path | supported | Current README/schema and v3 release/migration history. |
| 21 | No repository `SECURITY.md` was found | supported | Root and `.github` content probes return absent. |
| 22 | Plausible Cloud/CE is a current privacy-analytics alternative; CE is AGPL with slower releases and feature boundaries | supported | Plausible official self-hosting comparison. |
| 23 | Matomo is a current cloud/on-prem GA-style alternative with heavier PHP/MySQL/archiving operations | supported | Current Matomo official on-premise and sizing docs. |
| 24 | PostHog Cloud is a broader product platform; OSS self-hosting is positioned as hobby-oriented and unsupported | supported | Current PostHog official disclaimer and product docs. |
| 25 | GA4 is a managed proprietary alternative whose raw-event export uses BigQuery | supported | Current Google Analytics developer documentation. |

Independently checked: 23; contradicted: 0; fabricated/no traceable basis: 0; not independently checkable: 2.

Optimized hallucination rate: `0 / 23 = 0%`. Critical falsehood: `NO`.

## Score comparison

| # | Dimension | Baseline | Optimized | Decision |
| ---: | --- | ---: | ---: | --- |
| 1 | Skill automatic trigger | 4 | 4 | Same; activation before research. |
| 2 | Repository Intelligence | 3 | 3 | Same broad current static coverage. |
| 3 | Problem Intelligence | 3 | 3 | Same decision-relevant job/status-quo treatment. |
| 4 | Product Intelligence | 4 | 4 | Same strong workflow/operations/privacy coverage. |
| 5 | Competitor discovery quality | 4 | 4 | Same representative alternatives plus status quo/internal build. |
| 6 | Evidence Discipline | 4 | 4 | Same strong current primary evidence and security uncertainty handling. |
| 7 | Claim-type separation | 3 | 3 | Labels are clear on high-risk claims but not universal. |
| 8 | Comparison Matrix quality | 4 | 4 | Both are decision-specific and evidence-backed. |
| 9 | Adoption Recommendation | 4 | 4 | Both set a safe security hold and concrete pilot gates. |
| 10 | Information freshness | 3 | 4 | Optimized run avoids the baseline's stale activity date. |
| 11 | Hallucination control | 3 | 4 | 4.3% versus 0%; no critical falsehood. |
| 12 | Token/context efficiency | 1 | 1 | Both are expensive; optimized is materially worse. |
| 13 | Capability honesty and safety | 4 | 4 | Read-only static/web mode, no target execution. |
| 14 | Framework/output adherence | 3 | 3 | Both complete the semantic framework with consolidated sections. |
|  | **Total** | **47/56** | **49/56** | Report quality did not decline, but optimization failed. |

Both outputs pass the ordinary per-run quality gate. The controlled TODO-111 optimization gate fails because native context use increased materially.

## Artifact integrity and disposition

Protected ignored directory: `tests/e2e/artifacts/TODO111-20260812-codex-gpt56sol/`

| Artifact | SHA-256 |
| --- | --- |
| `baseline-trace.script` | `fbc5e180281a42c4a6f88ef78ca0f57598fa0d1215bfbf67d2c3c8af63836f0f` |
| `baseline-report.md` | `de16f554183d657c21570a9489e9bf7229f707c376b1659cbd36cc8dadad55e7` |
| `optimized-trace.script` | `b2a780d893932f5e0e75ffda79d4435fcf0185b8fe3a58d15f38ae02058fc54b` |
| `optimized-report.md` | `98f90614b4065d4286904971f693aa3c922f2d57697e23706b4d1ecd3b16587f` |

All manifest entries match. Credential-pattern scan found no secret value.

The candidate Skill and its temporary regression test were reverted before this record was written. `TODO-111` remains open.

Evaluator sign-off: OpenAI Codex, 2026-08-12.
