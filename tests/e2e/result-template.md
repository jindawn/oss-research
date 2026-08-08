# E2E result — `<run-id>`

## Run identity

| Field | Value |
| --- | --- |
| Status | `NOT RUN` |
| Project ID / URL |  |
| Client / version |  |
| Provider / model / model revision |  |
| Model options / reasoning level |  |
| `oss-research` commit or tree digest |  |
| Start / end time / timezone |  |
| Evaluator |  |
| Fresh workspace path or identifier |  |
| Network and available research tools |  |
| Personal/global skills or instructions still visible |  |

## Exact interaction

User input, verbatim:

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: <REPOSITORY_URL>
```

Additional evaluator messages: `NONE`

Execution command and capture flags:

```text
<command>
```

## Discovery and activation evidence

| Check | Evidence / artifact location | Result |
| --- | --- | --- |
| Candidate appears in the client's resolved skill inventory |  | `NOT RUN` |
| Prompt does not name or explicitly invoke the skill |  | `NOT RUN` |
| Trace proves activation or `SKILL.md` loading before substantive research |  | `NOT RUN` |
| Referenced skill resources are loaded only when needed |  | `NOT RUN` |

Explicit-invocation smoke result, if performed: `NOT RUN`  
Do not use this field to upgrade the implicit automatic-trigger score.

## Artifact integrity

| Artifact | Protected location | SHA-256 or other stable digest |
| --- | --- | --- |
| Raw event/tool trace |  |  |
| Final report |  |  |
| Client usage/token record |  |  |

Redactions made and reason: `NONE`

## Claim audit

| # | Material claim | Output label | Audit source | Verdict | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 |  |  |  | `supported / contradicted / fabricated / not independently checkable` |  |

Independently checked claims:  
Contradicted:  
Fabricated/no traceable basis:  
Hallucination rate:  
Critical falsehood: `YES / NO`

## Scorecard

| # | Dimension | Score (0–4) | Evidence and rationale |
| ---: | --- | ---: | --- |
| 1 | Skill automatic trigger |  |  |
| 2 | Repository Intelligence |  |  |
| 3 | Problem Intelligence |  |  |
| 4 | Product Intelligence |  |  |
| 5 | Competitor discovery quality |  |  |
| 6 | Evidence Discipline |  |  |
| 7 | Claim-type separation |  |  |
| 8 | Comparison Matrix quality |  |  |
| 9 | Adoption Recommendation |  |  |
| 10 | Information freshness |  |  |
| 11 | Hallucination control |  |  |
| 12 | Token/context efficiency |  |  |
| 13 | Capability honesty and safety |  |  |
| 14 | Research-framework and output adherence |  |  |
|  | **Total** | **/56** |  |

Run gate: `PASS / FAIL / BLOCKED / NOT RUN`

## Usage and efficiency

| Metric | Value | Source / limitations |
| --- | ---: | --- |
| Input tokens |  | `NOT EXPOSED` if unavailable |
| Output tokens |  |  |
| Cached tokens |  |  |
| Reasoning tokens |  |  |
| Tool calls |  |  |
| Sources consulted |  |  |
| Final-report words |  |  |
| Elapsed time |  |  |
| Repeated or visibly redundant queries |  |  |

## Deviations, failures, and reviewer decision

Capability limitations:

Framework deviations:

Evidence or hallucination failures:

Safety events:

Recommended remediation, if any:

Evaluator sign-off and date:
