# Evidence policy

Use this policy for every project report.

## Evidence levels

| Level | Evidence | Appropriate use |
| --- | --- | --- |
| A — Primary | Repository code, manifests, README, official docs/site, releases, changelog, license, maintainer announcements | Establish project behavior, stated intent, ownership, releases, license text, and official commercial terms. |
| B — Strong secondary | Maintainer interviews, reproducible third-party benchmarks, credible engineering case studies, reputable technical reporting | Corroborate adoption, performance, operational experience, and market context. |
| C — Community | Issues, pull requests, discussions, forums, Stack Overflow, Hacker News, Reddit, user reviews | Discover recurring pain, workarounds, sentiment, and real-world edge cases. Never generalize from one anecdote. |
| D — Inference | Analysis derived from cited evidence | Explain implications, risks, likely fit, and missing links. Keep it visibly labeled. |

Official material is primary evidence for what a project says or publishes, not independent proof that its marketing claims are true.

## Statement labels

- `FACT` — directly supported by accessible evidence. Attach a citation or repository path.
- `PROJECT CLAIM` — asserted by the project, vendor, or maintainer but not independently established.
- `INFERENCE` — reasoned conclusion from named facts. State the reasoning and confidence.
- `UNKNOWN` — material information could not be verified, is missing, or conflicts beyond resolution.

Use labels at the paragraph, bullet, or table-cell level where ambiguity is possible. A report need not prefix every ordinary sentence if the surrounding evidence table makes the status unmistakable.

## Claim ledger

Track decision-critical claims during research:

| Claim | Label | Source level | Source | As-of date | Confidence / notes |
| --- | --- | --- | --- | --- | --- |

Prioritize claims that affect adoption: license, project status, security posture, compatibility, deployment, pricing, maintenance, migration, performance, and competitor availability.

## Marketing and benchmarks

Words such as “fastest,” “easiest,” “enterprise-grade,” “production-ready,” “AI-native,” and “10x” default to `PROJECT CLAIM`.

A benchmark becomes corroborated only when its workload, versions, configuration, hardware, data, measurement method, and relevant competitors are sufficiently disclosed and the source is independent or reproducible. Otherwise describe the test narrowly and avoid a general performance verdict.

## Time-sensitive facts

Verify near the research date whenever possible:

- stars, forks, downloads, contributor counts;
- latest commit, release, supported versions, and project status;
- issue and pull-request queues;
- pricing, plan boundaries, acquisition, shutdown, and rename;
- license or governance changes;
- competitor availability and current product capabilities.

Always state the research date. If current verification is unavailable, write `Current status could not be independently verified` and do not replace current facts with model memory.

## Security advisories

When the research includes security posture, apply these constraints to every advisory or CVE:

1. Read the advisory source data (GitHub Security Advisory, NVD, or equivalent). Do not rely on release notes or version ordering alone.
2. Record `affected_versions` and `patched_versions` (or their equivalents) from the advisory. These fields are the authoritative fix record.
3. Compare the advisory publication date against release dates. A release published before an advisory cannot be a deliberate fix for that advisory unless the advisory explicitly names it as patched.
4. Do not infer that a vulnerability is fixed merely because a release with a higher version number exists. The presence of version N+1 does not prove that the issue disclosed after version N was addressed in N+1.
5. For any advisory affecting the current or latest release, label the fix status as `FACT` only when the `patched_versions` field or an explicit maintainer statement confirms the fix. Otherwise label it `UNKNOWN` or `INFERENCE` with stated reasoning.
6. High or Critical severity advisories that affect the latest release and have no confirmed fix must appear in the adoption recommendation and risk assessment.

## Conflicts and absence

When sources conflict:

1. Confirm they refer to the same edition, version, date, and deployment model.
2. Prefer applicable primary evidence, then newer evidence, then stronger methodology.
3. Show unresolved conflict when it could change the decision.

Absence of evidence is not evidence of absence. A missing security policy, roadmap, or benchmark may be a process signal, but it does not prove insecurity, abandonment, or poor performance.

## Citations

- Cite the exact page, file, release, issue, or commit when available.
- Place citations near the supported statement; do not rely on a long undifferentiated source dump.
- Include access or research dates for volatile web facts.
- For local repositories, cite relative paths and commit identifiers when available.
- Use community sources to illustrate a pattern only after checking multiple independent reports or clearly calling it an anecdote.
