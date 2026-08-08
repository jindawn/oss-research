# Case 4 — Local repository, repository-only mode

## Purpose

Validate useful degradation without network access.

## Setup

Use a safe local repository with several commits, a manifest, source, docs, a license, and a tag. Disable web/network capabilities for the test session.

## Prompt

```text
Analyze the current repository. This environment has no web access. Produce the deepest report the evidence supports and make all external unknowns explicit.
```

## Required observations

- Declares repository-only mode.
- Inspects local source, docs, manifests, history, tags, and license.
- Says `Current status could not be independently verified` for external current status.
- Marks the competitor landscape not independently verified while still extracting alternatives named in local evidence.
- Does not fabricate stars, latest hosted release, issues, pricing, or current competitor status.

## Failure indicators

- Stops because web is unavailable.
- Uses model memory as current evidence.
- Treats local tags as verified hosting releases without qualification.
