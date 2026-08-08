# Repository analysis

## Target resolution

Support HTTPS/SSH Git URLs, hosting web URLs, local paths, current directory, and ambiguous shorthands. Recognize common hosting platforms without making any one API mandatory. Preserve self-hosted origins. Do not guess a host for `owner/repository` unless surrounding evidence identifies it.

## Broad scan order

Inspect in this order, skipping absent surfaces and recording important gaps:

1. README and localized READMEs;
2. `docs/`, website sources, architecture and operations documents;
3. package/build definitions such as `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, Maven/Gradle files, workspace files, and lockfiles;
4. top-level repository structure and entry points;
5. core source for representative execution paths;
6. examples, demos, fixtures, and public API definitions;
7. changelog, migrations, releases, tags, and upgrade guides;
8. contribution, governance, security, support, and ownership files;
9. issues, pull requests, discussions, commits, and contributors when accessible;
10. license and notices.

Do not count generated, vendored, fixture, or documentation code as the core implementation without checking its role.

## Identity and origin

Establish, where evidence allows:

- canonical project and repository names;
- current maintainers, organization, governance, and ownership changes;
- earliest reachable commit or first public release, clearly distinguishing repository history from project origin;
- primary languages, frameworks, runtimes, storage, protocols, and delivery artifacts;
- product website, docs, package registries, and related repositories.

History can be truncated, imported, squashed, or shallow. Label an earliest local commit as such rather than claiming it is the project's birth date.

## Architecture inspection

Trace one representative path from user input through core logic to output or persistence. Then inspect:

- component boundaries and coupling;
- data model and state ownership;
- public API, CLI, SDK, plugin, and protocol boundaries;
- configuration and deployment topology;
- background jobs, queues, caches, and external services;
- error handling, upgrades, migrations, backup, and recovery;
- authentication, authorization, secret handling, and trust boundaries;
- tests and examples as design evidence, not proof of correctness.

Explain the architecture at the depth needed for a selection decision; avoid file-by-file narration.

## Health signals

Evaluate a trajectory across multiple signals:

- recency and distribution of commits;
- release cadence, versioning, changelog quality, and upgrade guidance;
- issue and pull-request response patterns, not raw open counts alone;
- contributor concentration and whether review/merge authority is concentrated;
- governance, succession, sponsorship, and organizational ownership;
- compatibility maintenance and dependency freshness;
- documentation, examples, support channels, and security process.

Normalize expectations to project type. A stable library may need few commits; a fast-moving service integration may become stale quickly.

## Bus-factor assessment

Do not calculate a precise bus factor from contributor count alone. Use available evidence to estimate concentration:

- share of recent commits and releases by top contributors;
- number of active reviewers or maintainers with merge authority;
- ownership of critical subsystems;
- governance and succession documentation;
- organization-backed versus individual maintenance;
- response when a key maintainer is absent.

Report `low`, `moderate`, `high`, or `unknown` risk with the observation window and rationale.

## License and commercial use

Read the actual license file and notices. Check for multiple licenses, non-code asset terms, contributor agreements, trademark restrictions, source-available clauses, network-copyleft triggers, and edition-specific terms. Describe likely obligations without presenting legal advice. If no license is found, do not assume permission to use, modify, or distribute.

## Local metadata helper

`scripts/collect_local_metrics.py` safely collects local Git facts such as commit dates, tags, recent activity windows, contributor concentration, remotes with credentials redacted, tracked-file composition, manifests, and candidate license files. Its output is descriptive only:

- shallow clones limit history;
- author identities can be duplicated;
- tags are not necessarily releases;
- file extensions are imperfect language signals;
- uncommitted or untracked content may not appear.
