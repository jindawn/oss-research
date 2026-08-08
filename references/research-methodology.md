# Research methodology

## 1. Frame the decision

Capture four items before gathering details:

- target repository or project;
- research date and accessible capabilities;
- likely adopter and decision horizon;
- decision to support: learn, trial, adopt, migrate, extend, invest, or compare.

If the user gives no decision context, optimize for a technical evaluation by an engineering team considering a proof of concept and possible production adoption.

## 2. Form hypotheses

Turn the request into questions that evidence can disprove:

- What user job does the project actually perform?
- What architecture and dependencies enable that job?
- What would block production adoption?
- Is maintenance concentrated or declining?
- Which alternatives appear in the same real buying decision?
- Under what conditions is the status quo cheaper or safer?

This prevents aimless browsing and README-shaped reports.

## 3. Scan broadly

Build a map before deep inspection:

1. identity, ownership, license, and stated positioning;
2. manifests, languages, repository topology, and main entry points;
3. docs, examples, releases, changelog, and contribution process;
4. commit, issue, pull-request, contributor, and governance signals;
5. official product, pricing, deployment, and ecosystem material;
6. vocabulary users employ for the underlying problem.

Record missing surfaces. “No changelog found” is different from “the project has no release discipline.”

## 4. Select deep dives

Prioritize evidence that can change the recommendation:

- critical runtime and data paths;
- extension and integration interfaces;
- deployment, upgrade, backup, security, and observability paths;
- code ownership and contributor concentration;
- boundaries between community and commercial editions;
- migration and export mechanisms;
- recurring issue or discussion themes;
- differentiators claimed against plausible alternatives.

Sample representative components for large repositories and state what was not inspected.

## 5. Triangulate

For high-impact claims, combine different evidence surfaces rather than collecting duplicate prose. Examples:

- “active” → recent commits + releases + maintainer responses;
- “extensible” → extension documentation + stable interfaces + real integrations;
- “production-ready” → release discipline + upgrade path + operational docs + adoption evidence;
- “low lock-in” → open format + export path + alternative implementations + license;
- “healthy community” → contributor distribution + response patterns + governance, not stars alone.

## 6. Search by problem, not brand

Derive neutral terms for the job, workflow, incumbent method, and target user. Use those terms to discover competitors and alternatives. Search brand-specific comparisons only after a problem-based candidate set exists.

## 7. Stop deliberately

Stop research when:

- each recommendation-changing claim has adequate evidence or is explicitly unknown;
- new sources mostly repeat known facts;
- competitor categories are represented without padding;
- remaining uncertainty is listed with a practical validation step.

When constrained, reduce breadth before compromising evidence labeling or recommendation clarity.
