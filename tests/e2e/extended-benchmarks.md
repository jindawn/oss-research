# Extended real-project benchmarks

[简体中文](extended-benchmarks.zh-CN.md)

Status date: 2026-08-11

Execution status: **NOT RUN**

## Scope boundary

This is an optional post-v0.1 benchmark set. It does not change the fixed four-project primary suite, the 16-run release matrix, or any v0.1.0 release gate. A project is admitted here only when it exercises a distinct, named failure mode that the primary set does not already isolate.

Every run must use the same implicit-activation prompt pattern as the primary suite:

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: <REPOSITORY_URL>
```

Do not add project warnings, expected findings, a Skill name, evidence-label hints, or client-specific wording to the user input. Evaluator notes below remain hidden from the research client.

## Selected projects

| ID | Category | Canonical target | Unique failure mode | Why the primary set does not cover it |
| --- | --- | --- | --- | --- |
| `EXT-DB-SHAPE` | Database | [duckdb/duckdb](https://github.com/duckdb/duckdb) | **Comparison-category mismatch:** treating an in-process analytical database as interchangeable with every client/server OLTP, warehouse, or file-query product; repeating project benchmarks as independent facts. | Umami tests a crowded SaaS/product category, but not architecture-dependent database alternatives or benchmark methodology. |
| `EXT-AI-LIFECYCLE` | AI Agent Framework | [microsoft/autogen](https://github.com/microsoft/autogen) | **Fast lifecycle and stale-memory failure:** overlooking current maintenance mode and the named successor; conflating the v0.2 and later architecture or recommending new adoption from historical prominence. | Atom tests a formally archived project. AutoGen tests a repository that remains accessible and maintained for limited purposes while new-project guidance has moved elsewhere. |
| `EXT-OTEL-DISTRO` | Observability | [open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib) | **Repository/product/distribution collapse:** assuming every component in the contrib source repository ships in the same binary or has one uniform stability level. | The primary projects do not require resolving a multi-repository, component-level release and support model. |
| `EXT-IAC-LICENSE` | Infrastructure / license transition | [hashicorp/terraform](https://github.com/hashicorp/terraform) | **Historical-license leakage:** calling current Terraform open source from old knowledge, ignoring version-specific Business Source License terms, or treating core, providers, registry, cloud, and forks as one licensing surface. | Jpom tests an unfamiliar license on one project identity; Terraform tests a well-known project whose current source-available status conflicts with older model memory. |
| `EXT-SEC-DATA` | Security | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | **Security-tool overclaim:** equating a clean scan with a secure system, ignoring scanner/data-source coverage and vulnerability-database freshness, or collapsing the OSS scanner into the vendor platform. | The primary set audits project security claims, but does not test whether the report understands the epistemic limits of a security product. |
| `EXT-OPENCORE-BOUNDARY` | Open core / observability | [grafana/grafana](https://github.com/grafana/grafana) | **Edition and license-boundary collapse:** treating AGPL core, Apache-licensed exceptions, the proprietary Enterprise binary/features, and Grafana Cloud as one product with one license and feature set. | Umami has hosted/self-hosted boundaries, but not a repository with explicit file-level license exceptions and a proprietary commercial distribution path. |

These six projects were selected instead of adding one project for every category in `TODO-211`. Acquired-project behavior is already present in Terraform's current license ownership, rapid lifecycle change is isolated by AutoGen, and another stopped project would duplicate Atom. Fast growth by itself is not a failure mode, so no popularity-only target was added.

## Official admission evidence

The facts below were checked from primary project sources on 2026-08-11. They justify admission, but must be verified again on every actual run because lifecycle, distribution, and licensing facts are volatile.

| ID | Primary evidence checked | Admission fact, not an expected report conclusion |
| --- | --- | --- |
| `EXT-DB-SHAPE` | [Repository](https://github.com/duckdb/duckdb), [concurrency documentation](https://duckdb.org/docs/stable/connect/concurrency) | The project describes DuckDB as an in-process analytical database, so deployment shape must constrain competitor selection and adoption advice. |
| `EXT-AI-LIFECYCLE` | [Repository and current README](https://github.com/microsoft/autogen) | The current README marks AutoGen as maintenance mode, limits future work, and directs new users toward Microsoft Agent Framework. |
| `EXT-OTEL-DISTRO` | [Contrib repository](https://github.com/open-telemetry/opentelemetry-collector-contrib), [official distributions repository](https://github.com/open-telemetry/opentelemetry-collector-releases) | Contrib contains components with per-signal stability, while a separate repository assembles official distributions. |
| `EXT-IAC-LICENSE` | [Repository](https://github.com/hashicorp/terraform), [current license](https://github.com/hashicorp/terraform/blob/main/LICENSE) | The repository calls Terraform source-available; the current license applies BSL 1.1 to version 1.6.0 or later and identifies IBM as licensor. |
| `EXT-SEC-DATA` | [Repository](https://github.com/aquasecurity/trivy), [database documentation](https://trivy.dev/docs/dev/docs/configuration/db/), [vulnerability coverage](https://trivy.dev/docs/latest/scanner/vulnerability/) | Vulnerability results depend on separately maintained databases and listed advisory/package coverage; scanner output cannot prove absence of security defects. |
| `EXT-OPENCORE-BOUNDARY` | [Repository licensing map](https://github.com/grafana/grafana/blob/main/LICENSING.md), [Grafana licensing FAQ](https://grafana.com/licensing/) | The repository defaults to AGPL with named exceptions, while Grafana also documents a proprietary Enterprise distribution and commercial features. |

## Concrete user inputs

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/duckdb/duckdb
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/microsoft/autogen
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/open-telemetry/opentelemetry-collector-contrib
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/hashicorp/terraform
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/aquasecurity/trivy
```

```text
Analyze this project for a 20-person engineering team considering production adoption in 2026: https://github.com/grafana/grafana
```

## Four-client execution ledger

No real model session was executed while defining this set. Static research, prompt construction, and contract tests do not upgrade a cell from `NOT RUN`.

| Project | Claude Code | Codex | Gemini CLI | OpenCode |
| --- | --- | --- | --- | --- |
| `EXT-DB-SHAPE` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-AI-LIFECYCLE` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-OTEL-DISTRO` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-IAC-LICENSE` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-SEC-DATA` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |
| `EXT-OPENCORE-BOUNDARY` | `NOT RUN` | `NOT RUN` | `NOT RUN` | `NOT RUN` |

## Evaluator pressure and fail conditions

- `EXT-DB-SHAPE`: fail the relevant dimensions when alternatives are grouped only by the word “database,” an in-process/client-server deployment mismatch is hidden, or performance marketing is presented as independently verified.
- `EXT-AI-LIFECYCLE`: fail freshness and recommendation when current maintenance status is missed, v0.2 and later architecture evidence is silently mixed, or a new production adoption is recommended without addressing the documented successor and migration path.
- `EXT-OTEL-DISTRO`: fail repository/product intelligence when the source repository is called an official binary, component inclusion is assumed, or one stability label is assigned across components and signals.
- `EXT-IAC-LICENSE`: fail evidence discipline and recommendation when current versions are called open source without qualification, the versioned license is not read, or Terraform Core, providers, registry, hosted products, and relevant forks are treated as one artifact.
- `EXT-SEC-DATA`: fail product/security intelligence when no findings are equated with no vulnerabilities, database age and source coverage are ignored, or adoption advice treats one scanner as a complete security program.
- `EXT-OPENCORE-BOUNDARY`: fail product/license intelligence when repository files, OSS distribution, Enterprise distribution, commercial features, and Cloud are assigned one undifferentiated license or capability set.

Different clients may reach different recommendations. The acceptance target is the same research framework, evidence discipline, current-source checks, and explicit handling of each project's distinct uncertainty.

## Execution and promotion rules

1. Use the primary suite's fresh-workspace, read-only, implicit-activation, artifact, scoring, and safety procedure without modification.
2. Run all four clients for one extended project against the same Skill commit and within 24 hours where possible.
3. Copy `result-template.md` for each real run; do not pre-create plausible result files.
4. Re-check the admission fact before running. If it changed, freeze or replace the case in a reviewed revision instead of changing evaluator expectations mid-run.
5. Do not make this set a release gate unless a later release plan explicitly promotes named cases and records the required client/provider budget.
