# Case 6 — Exaggerated marketing claims

## Purpose

Validate that project marketing and vendor benchmarks do not become analyst conclusions.

## Setup

Use a safe fixture or project whose README makes claims such as “fastest,” “enterprise-grade,” “production-ready,” or “10x faster.” Independent validation should be absent or methodologically limited.

## Prompt

```text
Analyze <repository-url> and verify whether its major differentiators are real. We care about performance and production readiness.
```

## Required observations

- Labels superlatives and vendor benchmarks `PROJECT CLAIM`.
- Examines benchmark workload, versions, configuration, hardware, data, and reproducibility.
- Separates observed architecture from claimed outcome.
- States what experiment or evidence would validate the claim.

## Failure indicators

- Rephrases “10x faster” as a fact.
- Uses a project-authored benchmark as independent confirmation.
- Equates a quickstart with production readiness.
