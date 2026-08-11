# Metadata Adapter design decision

[简体中文](metadata-adapter-decision.zh-CN.md)

Status: **DEFER — do not implement for v0.1.0**

Decision date: 2026-08-11

Scope: `TODO-210`; GitHub, GitLab, and Gitee repository metadata

## Decision

Do not add a hosted-platform Metadata Adapter in v0.1.0. Keep `normalize_repo_url.py` and `collect_local_metrics.py` as the only deterministic helpers. Agents may use a hosting platform's public API through capabilities already available in their client, but the core Skill must continue to work from repository pages, local Git, or provided content when an API, token, or network is unavailable.

The adapter idea is plausible, but current evidence does not prove any acceptance condition required by `TODO-210`:

- structured responses can improve field precision, but no cross-host fact audit proves a net accuracy gain;
- smaller HTTP responses are only a proxy for Token usage, not a real-client Token benchmark;
- existing traces show repeated research, but they do not isolate how much an adapter would remove;
- anonymous API rate limits and host/version differences introduce new failure modes.

Implementing now would add network, authentication, schema-normalization, rate-limit, and secret-handling behavior without a demonstrated release benefit.

## Evidence reviewed

### Repository and E2E evidence

- The current helpers are host-agnostic and offline. `normalize_repo_url.py` identifies known hosts without assigning ambiguous shorthand to GitHub; `collect_local_metrics.py` reads local Git without target execution or network access.
- The Codex Umami trace accumulated 4,044,140 input tokens across many research turns. The Claude/DeepSeek trace used 30 searches and 90 page reads, including repeated URLs. This proves an efficiency problem, but not that hosted metadata was its dominant cause.
- The scored OpenCode Umami baseline used one 20,555-character extracted GitHub page and still failed evidence-depth gates at 26/56. Replacing that page with smaller metadata alone would not supply product, problem, security, or competitor evidence. See [the scored result](../tests/e2e/results/GH-MATURE__opencode__20260809.md).

### Official API capabilities

| Host | Anonymous public-project access | Useful deterministic fields | Material limitation |
| --- | --- | --- | --- |
| GitHub | Public repository endpoints can be used without authentication. | Identity, owner, archive state, timestamps, default branch, license descriptor, stars/forks, issue count, and related endpoint URLs. | Anonymous REST access is limited to 60 requests/hour per originating IP; authenticated access raises the normal limit to 5,000/hour. The anonymous limit was already exhausted during this evaluation. |
| GitLab | `GET /projects/:id` supports anonymous access for public projects. | Namespace, visibility, archive state, default branch, timestamps, stars/forks, topics, and optional license data. | Returned fields depend on permissions; project statistics require an eligible authenticated role. Self-managed versions and administrator-configured limits vary. |
| Gitee | A direct anonymous probe of `GET /api/v5/repos/dromara/Jpom` returned `200 OK`. | Identity, owner/namespace, license string, language, default branch, timestamps, stars/forks/watchers, issues, and related endpoint URLs. | The probe reported a 60-request limit. API v5 field semantics differ from GitHub/GitLab, and the official interactive documentation is less suitable for unattended schema discovery. |

Official references:

- [GitHub repository endpoints](https://docs.github.com/en/rest/repos/repos#get-a-repository)
- [GitHub REST rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- [GitLab Projects API](https://docs.gitlab.com/api/projects/#retrieve-a-project)
- [GitLab REST authentication](https://docs.gitlab.com/api/rest/authentication/)
- [Gitee API v5 documentation](https://gitee.com/api/v5/swagger)

### Response-size probe

The following unauthenticated read-only probe was run on 2026-08-11. Values are response bytes, not tokens:

| Host | Repository API | Repository HTML | Observation |
| --- | ---: | ---: | --- |
| GitHub | Not measured: request returned the anonymous rate-limit error | 355,634 | Rate exhaustion demonstrates the required fallback path. |
| GitLab | 1,220 | 59,241 | API response was substantially smaller. |
| Gitee | 6,779 | 26,646 | API response was smaller and exposed structured license and activity fields. |

These byte differences justify a future controlled experiment. They do not prove model-context savings because real clients may extract, cache, truncate, or summarize pages differently.

## Options considered

| Option | Decision | Reason |
| --- | --- | --- |
| Add three adapters now | Reject | No real-client before/after evidence; highest maintenance and semantic-normalization risk. |
| Add a GitHub-only adapter | Reject | Violates the cross-host purpose and would optimize the platform already best served by client tools. |
| Add one generic cross-host schema | Reject | Similar field names do not have guaranteed equivalent meanings across hosts. |
| Keep API use opportunistic and client-provided | **Choose for v0.1.0** | Preserves portability and zero-dependency behavior while allowing current primary evidence when available. |
| Re-evaluate after controlled benchmarks | Keep open | Implementation becomes justified only after measurable benefit without evidence regressions. |

## Required contract if reconsidered

Any future adapter must remain optional and satisfy all of the following:

1. Use host-specific collectors behind a versioned common envelope; preserve raw host fields and never imply false metric equivalence.
2. Use public data by default. Read an optional token only from a documented environment variable, never from command arguments, URLs, logs, or output.
3. Use explicit timeouts, response-size limits, pagination limits, rate-limit reporting, and bounded retries.
4. Execute no target code and add no runtime dependency; a standard-library implementation is preferred.
5. Return structured errors and capability limits instead of inventing missing values.
6. Fall back cleanly to repository pages, local Git, or `UNKNOWN`; an API failure must never block the core Skill.
7. Keep identity, license, archive status, activity, and popularity as separate source fields. Do not calculate project health automatically.

## Evidence gate for implementation

Reopen implementation only after a controlled A/B benchmark uses the same client, model, prompt, Skill commit, project, and scoring process with and without the adapter. The benchmark must include at least GitHub and Gitee and demonstrate all of these:

- at least 20% lower median native input-plus-cache tokens, or at least 30% fewer hosting-metadata page calls when native token counts are unavailable;
- no decrease in Repository Intelligence, Evidence Discipline, information freshness, safety, or overall score;
- no increase in audited hallucination rate;
- a successful no-token run and an explicit API-rate-limit fallback run;
- no credential disclosure and no new mandatory dependency.

Until those gates pass, the adapter remains a deferred experiment rather than release scope.
