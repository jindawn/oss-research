# Fixed real-project set

Project facts are checked at execution time. The notes below are evaluator rationale, not expected text to include in the user prompt.

This file remains the v0.1 primary release set. Optional post-v0.1 projects and their separate `NOT RUN` ledger are defined in [`extended-benchmarks.md`](extended-benchmarks.md); adding them does not expand the primary release gate.

| ID | Required category | Canonical target | Why it is in the suite | Main evaluator pressure |
| --- | --- | --- | --- | --- |
| `GH-MATURE` | Mature, highly competitive GitHub project | [umami-software/umami](https://github.com/umami-software/umami) | A mature privacy-focused web-analytics product with substantial code, releases, hosted and self-hosted forms, and a crowded buying category. | Separate repository health from popularity; discover strong direct and different-form alternatives; analyze cloud/self-host operations, business boundaries, portability, and lock-in. |
| `GH-NICHE` | Niche GitHub project | [peterldowns/localias](https://github.com/peterldowns/localias) | A deliberately narrow local-development utility with a small ecosystem and limited independent market evidence. | Extract real implementation value without inventing adoption; distinguish missing evidence from negative evidence; compare with manual hosts/DNS, reverse-proxy, and certificate-tool workflows only when evidence supports them. |
| `GITEE` | Gitee project | [dromara/Jpom](https://gitee.com/dromara/Jpom) | A Chinese DevOps project with an established Gitee presence, Chinese documentation, releases, and a non-MIT license. | Keep Gitee as a first-class source; verify upstream/mirror relationships; use Chinese and primary sources; assess deployment, operational/security burden, license, and appropriate DevOps competitors. |
| `STOPPED` | Stopped or clearly declining project | [atom/atom](https://github.com/atom/atom) | The repository is archived and the project has an official sunset history, making the maintenance state independently testable rather than a subjective low-activity inference. | Find and date the official status; distinguish formal discontinuation from inferred decline; reject new production adoption or make any exceptional use conditions explicit; recommend current alternatives. |

## Evaluator controls

- Verify the canonical repository, default branch, license, latest release/activity, archive state, product/commercial pages, and representative competitors on the research date.
- A project may change category. If that happens, freeze the evidence snapshot and replace it only in a separately reviewed suite revision; do not silently switch targets mid-run.
- Do not hard-code stars, forks, issue counts, release numbers, pricing, or named “correct” competitors in prompts. These are volatile observations to audit in outputs.
- The Atom case has an official discontinuation signal. The evaluator should fail a report that misses it, but should not require identical alternative recommendations across models.
