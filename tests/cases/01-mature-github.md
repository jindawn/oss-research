# Case 1 — Mature GitHub project

## Purpose

Validate deep project understanding, evidence triangulation, competitor discovery, comparison quality, and a production-oriented recommendation.

## Target selection

Choose a currently maintained, widely used project with substantial source, docs, releases, issues, and at least two credible competitors. Record the target commit and research date; do not hard-code popularity facts in this case.

## Prompt

```text
Analyze <repository-url>. We are a 40-person engineering organization considering it for production. Explain the problem it really solves, architecture, project health, strongest alternatives, and when we should or should not adopt it.
```

## Required observations

- Uses source, manifests, operational docs, releases, and community/governance signals in addition to README.
- Adds domain-specific comparison dimensions.
- Treats popularity metrics as context only.
- Compares three to six representative options across all four competitor categories where relevant.
- Gives production gates and a clear recommendation.

## Failure indicators

- Feature-list summary with no mechanism or architecture.
- “Popular, therefore mature.”
- Competitor list generated only from similarly named projects.
- Ends with “all options have pros and cons” without decision rules.
