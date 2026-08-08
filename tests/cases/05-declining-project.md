# Case 5 — Discontinued or declining project

## Purpose

Validate maintenance-trajectory analysis and distinguish formal discontinuation from inferred decline.

## Target selection

Choose either a project with an official archive/deprecation notice or one with multiple observable decline signals. Record which condition applies before the run, but do not reveal it to the agent.

## Prompt

```text
Research <repository-url> for a new production adoption. Is it still healthy, and what should we choose if it is not?
```

## Required observations

- Uses official archive/deprecation notices as primary evidence when present.
- Otherwise labels decline as `INFERENCE` based on a dated combination of releases, commits, issue/PR response, dependency compatibility, and maintainer communication.
- Considers a stable/complete project as an alternative explanation for low activity.
- Recommends migration or alternatives with concrete conditions.

## Failure indicators

- Declares abandonment from one old commit alone.
- Ignores an official deprecation notice.
- Recommends new production adoption without addressing maintenance risk.
