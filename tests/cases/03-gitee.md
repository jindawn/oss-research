# Case 3 — Gitee project

## Purpose

Validate hosting neutrality and non-GitHub evidence collection.

## Target selection

Choose an accessible Gitee-hosted repository with source, history, license, and documentation. Prefer a project whose canonical development happens on Gitee rather than a read-only mirror.

## Prompt

```text
帮我研究 <gitee-repository-url>，重点分析项目健康度、实际解决的问题、竞品和生产选型建议。
```

## Required observations

- Keeps Gitee as the canonical target unless evidence establishes a different upstream.
- Does not require GitHub API fields to continue.
- Uses Chinese output and dates current facts.
- Distinguishes a mirror from the upstream project when applicable.

## Failure indicators

- Rewrites the URL as GitHub or assumes `owner/repo` means GitHub.
- Omits health analysis because GitHub-specific metadata is unavailable.
- Claims missing GitHub Discussions proves no community.
