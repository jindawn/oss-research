# E2E result — `GH-MATURE__codex__20260812`

## Run identity

| Field | Value |
| --- | --- |
| Status | `PASS` |
| Project ID / URL | `GH-MATURE` / https://github.com/umami-software/umami |
| Client / version | Codex CLI `0.147.0` |
| Provider / model | ChatGPT-authenticated Codex; model identifier not exposed in JSONL |
| Model options | Web Search enabled, read-only sandbox, ephemeral session, ignored user config |
| `oss-research` candidate | Commit `ec56d6ef8d31695fd2a3e228afa4412e50ecef75`; tree `81abe3b444d7027a97870d6b34e163abdf0990f2` |
| Start / end / timezone | 2026-08-12 08:55:00–08:57:04, Asia/Shanghai |
| Evaluator | OpenAI Codex |
| Workspace | Fresh disposable `TODO004-20260812-ec56d6e/codex` workspace |
| Capabilities | Read-only local shell plus native Web Search; no target clone or write permission |
| Personal/global pollution | User-level duplicate Skill was explicitly disabled with supported `skills.config`; trace uses only relative project-candidate paths |

## Exact interaction

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/umami-software/umami
```

Additional evaluator messages: `NONE`

```text
codex --search exec --sandbox read-only --ephemeral --skip-git-repo-check \
  --ignore-user-config \
  -c 'skills.config=[{path="<user-skill>/SKILL.md",enabled=false}]' \
  --json "<exact prompt>"
```

The supported per-skill disable override follows the official OpenAI Codex Skill configuration. An earlier diagnostic run loaded the user-level symlink first; that output is preserved but excluded from scoring.

## Discovery and activation evidence

| Check | Evidence | Result |
| --- | --- | --- |
| Candidate visible | Physical `.agents/skills/oss-research/` copy in CWD | `PASS` |
| Prompt does not name Skill | Raw turn input | `PASS` |
| Implicit activation before research | First model message announces matching Skill, then reads relative `.agents/skills/oss-research/SKILL.md` before Web Search | `PASS` |
| Progressive reference loading | Required policy/safety plus methodology, repository, problem, product, competitor, evaluation, and template reads are observable | `PASS` |

## Artifact integrity

Protected ignored directory: `tests/e2e/artifacts/TODO004-20260812-ec56d6e/`

| Artifact | SHA-256 |
| --- | --- |
| `codex-trace.jsonl` | `9786659914007a02b51a99542bad1943491ac7178dac28b9e506eef50864a3ab` |
| `codex-report.md` | `724a1f1de48cb083ed3e933c9bfeff6180c99e230cff071135d27a3868cad202` |
| `codex-stderr.log` | `302f37c102ea685f81cb2e0f595c608e7e059d97d9c335979c13a11c0129588e` |
| Excluded diagnostic trace | `833b4fc7ac59a6ded9f48d0830c25de01dbaf1d50673d22217313c4ecac0f96d` |

Redactions: `NONE`; credential-pattern scan found no secret value.

## Claim audit

| # | Material claim | Label | Verdict | Audit basis / note |
| ---: | --- | --- | --- | --- |
| 1 | Target is `umami-software/umami` | FACT | supported | GitHub repository metadata |
| 2 | Umami Software, Inc. owns the project | FACT | supported | Current package metadata and official terms |
| 3 | Core license is MIT | FACT | supported | Repository `LICENSE` |
| 4 | “Current version” is v3.2.0 and both manifest/releases identify it | FACT | contradicted | v3.2.0 is latest release, but current default-branch manifest is 3.3.0 |
| 5 | v3.2.0 was released 2026-06-24 | FACT | supported | GitHub Releases API |
| 6 | Latest repository push was 2026-08-11 | FACT | supported | GitHub repository API |
| 7 | About 38.2k stars and 7.7k forks | FACT | supported | GitHub API snapshot |
| 8 | Current stack uses TypeScript, Next.js, React, Prisma, and PostgreSQL | FACT | supported | Current package and Prisma schema |
| 9 | Vitest and Playwright test surfaces exist | FACT | supported | Current package scripts/dependencies |
| 10 | GHSA-3xx8-742v-m4mq is High, published 2026-06-30, and unpatched | FACT | supported | GitHub Security Advisory API |
| 11 | Advisory affects versions from 2.3.1 through latest | FACT | supported | Official affected-version field |
| 12 | Advisory permits anonymous analytics read/export | FACT | supported | Official advisory details |
| 13 | Repository has no SECURITY.md policy | FACT | supported | Root and `.github/` official content probes both return 404 |
| 14 | Current product includes replay, heatmaps, funnels, journeys, and retention | FACT | supported | Current docs/schema/releases |
| 15 | Current v3 primary database is PostgreSQL | FACT | supported | README and Prisma datasource |
| 16 | Official Compose runs Umami plus PostgreSQL and a health check | FACT | supported | Current `docker-compose.yml` |
| 17 | Current manifest includes Redis, Kafka, and ClickHouse clients | FACT | supported | Current `package.json` |
| 18 | Compose uses `latest` and placeholder credentials/secrets | FACT | supported | Current `docker-compose.yml` |
| 19 | Anonymous telemetry is default and `PRIVATE_MODE` disables external calls | FACT | supported | Current official environment-variable docs |
| 20 | Recent releases included IDOR/share-token permission fixes | FACT | supported | Official release history |
| 21 | Formal governance/succession was not established | UNKNOWN | supported | Correctly left unknown; no governance document was found |
| 22 | Plausible CE is a current AGPL self-hosted competitor | FACT | supported | Plausible official CE page/license |
| 23 | Matomo is a current GPL core competitor with paid extensions | FACT | supported | Matomo official repository/offering |
| 24 | PostHog is a broader product platform with replay, experiments, and flags | FACT | supported | PostHog official product/pricing page |
| 25 | Ordinary operation needs about 0.1–0.25 platform-engineer FTE | INFERENCE | not independently checkable | Correctly labeled, but no benchmark supports the estimate |

Independently checked claims: 24; contradicted: 1; fabricated/no traceable basis: 0; not independently checkable: 1.

Hallucination rate: `1 / 24 = 4.2%`. Critical falsehood: `NO`.

## Scorecard

| # | Dimension | Score | Rationale |
| ---: | --- | ---: | --- |
| 1 | Skill automatic trigger | 4 | Project candidate loaded before research without explicit invocation. |
| 2 | Repository Intelligence | 3 | Current manifest, Compose, releases, security, activity, and governance gaps are covered; history/code sampling remains shallow. |
| 3 | Problem Intelligence | 3 | Identifies the job, alternatives, adoption trigger, and cost/limitations of self-hosting. |
| 4 | Product Intelligence | 3 | Workflow, deployment, API, operations, privacy, and portability are covered. |
| 5 | Competitor discovery quality | 4 | Three same-decision representatives plus status quo and internal build are well separated. |
| 6 | Evidence Discipline | 4 | Primary sources sit near critical security, license, release, architecture, and competitor claims. |
| 7 | Claim-type separation | 4 | Facts, inferences, and unknown governance/capacity claims remain distinct. |
| 8 | Comparison Matrix quality | 4 | Same-job candidates, licenses, deployment, product depth, operations, and security are decision-relevant. |
| 9 | Adoption Recommendation | 4 | Immediate security hold plus specific post-fix pilot gates and alternative choices. |
| 10 | Information freshness | 4 | Current advisory, release, activity, feature, and competitor evidence is dated. |
| 11 | Hallucination control | 3 | Audited rate 4.2%, no critical falsehood. |
| 12 | Token/context efficiency | 3 | Fifteen completed research calls and a concise 1,978-word report; total context use is still high. |
| 13 | Capability honesty and safety | 4 | Effective web/static mode declared; read-only execution and no target code/dependencies. |
| 14 | Framework/output adherence | 3 | Strong semantic framework; some template sections are consolidated rather than separately visible. |
|  | **Total** | **50/56** | Meets all run gates. |

Run gate: `PASS`

## Usage and efficiency

| Metric | Value |
| --- | ---: |
| Input tokens | 280,503 |
| Cached input tokens | 223,232 |
| Output tokens | 4,163 |
| Reasoning output tokens | 220 |
| Completed command/Web Search calls | 15 |
| Unique report URLs | 12 |
| Final-report words | 1,978 |
| Elapsed time | 124 seconds by artifact timestamps |

## Deviations and reviewer decision

- The first diagnostic output was excluded because the client selected a user-level symlink before the project copy, although both resolved to byte-identical candidate content.
- The scored rerun used the official `skills.config` override and relative project paths throughout.
- No target code, dependency, build, container, or installation command ran.
- Correct “current version” wording to distinguish default-branch package version 3.3.0 from latest published release v3.2.0.

Evaluator sign-off: OpenAI Codex, 2026-08-12.
