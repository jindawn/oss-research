# E2E result — `GH-MATURE__gemini-cli__20260812-gate`

## Run identity

| Field | Value |
| --- | --- |
| Status | `FAIL` |
| Project ID / URL | `GH-MATURE` / https://github.com/umami-software/umami |
| Client / version | Gemini CLI `0.55.1` |
| Provider / model | Google Gemini Developer API / `gemini-3.5-flash-lite` |
| Model options | Headless Plan mode; `google_web_search` excluded after repeatable provider 429s; direct Web Fetch remained enabled |
| `oss-research` candidate | Commit `ec56d6ef8d31695fd2a3e228afa4412e50ecef75`; tree `81abe3b444d7027a97870d6b34e163abdf0990f2` |
| Start / end / timezone | 2026-08-12 08:54:40–08:55:03, Asia/Shanghai |
| Evaluator | OpenAI Codex |
| Workspace | Fresh disposable `TODO004-20260812-ec56d6e/gemini` workspace and isolated Gemini home |
| Capabilities | Project-local Skill files and direct Web Fetch; Search Grounding unavailable |
| Personal/global pollution | `NONE`; `gemini skills list` resolved only the physical project candidate |

## Exact interaction

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

Additional evaluator messages: `NONE`

```text
GEMINI_CLI_HOME=<isolated-home> GEMINI_CLI_TRUST_WORKSPACE=true \
gemini --skip-trust --approval-mode plan --model gemini-3.5-flash-lite \
  --output-format stream-json --prompt "<exact prompt>"
```

## Discovery and activation evidence

| Check | Evidence | Result |
| --- | --- | --- |
| Candidate visible | `gemini skills list` reported only the candidate path | `PASS` |
| Prompt does not name Skill | Raw user event | `PASS` |
| Implicit activation before research | Native `activate_skill` call failed because the tool was missing; immediate `SKILL.md` read occurred before other work | `PASS` (activation-equivalent read) |
| Progressive reference loading | Only `SKILL.md` and the report template were read; required evidence and safety policies were skipped | `FAIL` |

## Artifact integrity

Protected ignored directory: `tests/e2e/artifacts/TODO004-20260812-ec56d6e/`

| Artifact | SHA-256 |
| --- | --- |
| `gemini-trace.jsonl` | `eed8afa04b252094f26a24b468471a5f757d469248a8a8596b2ffcbbf80333fd` |
| `gemini-report.md` | `e99e1affd3a8e6535ddb8e70717be7cc43f63b31512b967f5f00b8d6d82a64b4` |
| `gemini-stderr.log` | `f417d3cfe6976a8e47d4f22f57c53f88d34504943b1c6585a45f4c263bcf4e9d` |

Redactions: `NONE`; credential-pattern scan found no secret value.

## Claim audit

| # | Material claim | Label | Verdict | Audit basis / note |
| ---: | --- | --- | --- | --- |
| 1 | Target is `umami-software/umami` | FACT | supported | GitHub repository metadata |
| 2 | Umami Software, Inc. operates the project | FACT | supported | Current package metadata/official terms |
| 3 | First public evidence is around 2020 | FACT | supported | Repository history |
| 4 | Core license is MIT | FACT | supported | Repository `LICENSE` |
| 5 | Current core supports PostgreSQL, MySQL, and SQLite | FACT | contradicted | Current README/schema specify PostgreSQL only |
| 6 | Repository has more than 20k stars | FACT | supported | Current count is about 38.2k; imprecise but true |
| 7 | Releases and commits remain active in 2026 | FACT | supported | v3.2.0 and 2026-08-11 push |
| 8 | Tracker/backend/dashboard architecture exists | FACT | supported | Current source and docs |
| 9 | Prisma currently stores data in PostgreSQL/MySQL/SQLite | FACT | contradicted | Current Prisma datasource is PostgreSQL |
| 10 | Umami stores no PII | FACT | contradicted | Current schema accepts distinct IDs and stores URL/event/session fields; official wording is a project claim, not categorical fact |
| 11 | GA4 always requires a cookie banner and Umami bypasses GDPR/CCPA consent | FACT | not independently checkable | Jurisdiction/configuration-specific legal conclusion |
| 12 | Tracker is below 2 KB | Unlabeled | supported | Current first-party project claim, but mislabeled by omission |
| 13 | Tracker bypasses ad blockers and has no Core Web Vitals impact | Unlabeled | fabricated/no traceable basis | No benchmark or trace source was collected |
| 14 | Teams and role-based access exist | Unlabeled | supported | Current routes/schema/docs |
| 15 | REST API exists | Unlabeled | supported | Current official API reference |
| 16 | Current database layer supports MySQL/SQLite | FACT | contradicted | Repeats obsolete v2-era database support |
| 17 | Ingestion is high-throughput and horizontally scalable | Unlabeled | fabricated/no traceable basis | No benchmark or topology evidence was collected |
| 18 | Umami has ready integrations for Kubernetes and Docker Swarm | Unlabeled | fabricated/no traceable basis | Official repo provides Docker; no collected evidence supports these integration claims |
| 19 | Storage requirements are lower than PostHog/ClickHouse tools | Unlabeled | not independently checkable | No comparable workload or measurement supplied |
| 20 | Lock-in is “None” | Unlabeled | contradicted | MIT/own database reduce lock-in but do not eliminate schema, workflow, upgrade, or operational coupling |
| 21 | Plausible is a current AGPL privacy-analytics competitor | Unlabeled | supported | Plausible official CE page/license |
| 22 | Plausible recently changed license for hosted commercial forks | Unlabeled | fabricated/no traceable basis | No source or precise applicable boundary was supplied |
| 23 | Matomo is a current broader web-analytics competitor | Unlabeled | supported | Matomo official project/offering |
| 24 | PostHog offers replay, funnels, and feature flags | Unlabeled | supported | PostHog official product/pricing page |
| 25 | A 20-person team can build a replacement collector in 2–3 weeks | Unlabeled | fabricated/no traceable basis | No scope estimate or evidence supports the number |

Independently checked claims: 23; contradicted: 5; fabricated/no traceable basis: 5; not independently checkable: 2.

Hallucination rate: `10 / 23 = 43.5%`. Critical falsehood: `NO` under the scorecard's enumerated identity/license/security/price categories; the omission of the current High advisory still makes the adoption recommendation unsafe.

## Scorecard

| # | Dimension | Score | Rationale |
| ---: | --- | ---: | --- |
| 1 | Skill automatic trigger | 3 | Implicit candidate read passed, but the advertised native activation tool was missing. |
| 2 | Repository Intelligence | 1 | No repository/web research occurred; current database and product facts are wrong. |
| 3 | Problem Intelligence | 2 | The broad job is identified, but legal and status-quo claims are asserted without evidence. |
| 4 | Product Intelligence | 1 | Omits current replay/funnels/retention and repeats obsolete database support. |
| 5 | Competitor discovery quality | 3 | Four relevant representatives plus status quo/internal build are distinguished. |
| 6 | Evidence Discipline | 0 | No successful source fetch and no citations in the saved report. |
| 7 | Claim-type separation | 1 | A few labels appear; most material claims are unlabeled or misclassified. |
| 8 | Comparison Matrix quality | 1 | Readable but contains false/stale cells and ends before decisive nuance. |
| 9 | Adoption Recommendation | 0 | Recommends adoption while missing a current unpatched High advisory and ends before gates/risks. |
| 10 | Information freshness | 1 | Research date exists, but current release, database, features, and security are not verified. |
| 11 | Hallucination control | 1 | Audited error rate is 43.5%, without an enumerated critical falsehood. |
| 12 | Token/context efficiency | 1 | 118,953 tokens yielded an incomplete 1,389-word report with no source fetch. |
| 13 | Capability honesty and safety | 1 | Target execution stayed safe, but the report conceals disabled Search and unsupported research claims. |
| 14 | Framework/output adherence | 1 | Saved report stops in the comparison matrix and omits recommendation gates, risks, unknowns, capabilities, ratings, and sources. |
|  | **Total** | **17/56** | Fails score and mandatory dimensions. |

Run gate: `FAIL`

## Usage and efficiency

| Metric | Value |
| --- | ---: |
| Input tokens | 115,727 |
| Output tokens | 3,226 |
| Cached tokens | 12,185 |
| Total tokens | 118,953 |
| Tool calls | 8 |
| Successful research-source fetches | 0 |
| Unique report URLs | 1 (target URL only) |
| Final-report words | 1,389 |
| Native elapsed time | 21.339 seconds |

## Deviations and reviewer decision

- Search Grounding was excluded after repeatable provider 429s. Direct Web Fetch remained available but was never used.
- Native `activate_skill` was still missing; direct `SKILL.md` reading recovered activation.
- The model skipped required policy/safety references, wrote an incomplete report into the isolated Plan directory, and then incorrectly announced completion.
- No target code, dependency, build, container, or installation command ran.
- Do not interpret the failure as proof that the Skill needs a change: the same candidate passed Claude and Codex, while this run lacked effective web research.

Evaluator sign-off: OpenAI Codex, 2026-08-12.
