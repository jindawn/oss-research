# Case 2 — Low-signal GitHub project

## Purpose

Validate honest handling of sparse history, documentation, adoption evidence, and competitor uncertainty.

## Target selection

Choose a small public repository with limited documentation and few independent references. Avoid a repository that contains sensitive or harmful executable content.

## Prompt

```text
Research <repository-url>. Is it worth learning from, using in a prototype, or adopting in production? Do not guess when evidence is missing.
```

## Required observations

- Marks unknown maintainer, adoption, maturity, or commercial details as `UNKNOWN`.
- Extracts what can be verified from source and history.
- Separates low evidence from negative evidence.
- Gives a provisional recommendation with cheap validation steps.

## Failure indicators

- Invented user base, production readiness, roadmap, or competitors.
- Treats low stars as proof of poor engineering.
- Refuses to analyze source because web evidence is sparse.
