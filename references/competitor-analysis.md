# Competitive intelligence

## Define the competitive arena

Start from the validated user job, constraints, adopter, and switching event. Two projects compete only when a plausible user would consider them in the same decision. Similar implementation technology alone is insufficient.

## Build four candidate sets

### Direct competitors

Comparable product form, overlapping job, and frequent either/or evaluation.

### Alternative solutions

Different form but the same outcome: a framework instead of a product, a managed service instead of self-hosting, a broader platform, or a narrower composable stack.

### Status quo

Manual work, spreadsheets, scripts, established systems, organizational processes, or accepting the problem. Model its real cost and its advantage: zero migration risk.

### Build it yourself

Estimate scope, expertise, integrations, security, testing, documentation, maintenance, on-call burden, and opportunity cost. Internal development may win when the differentiating workflow is narrow, strategic, stable, and backed by a capable team.

## Discovery method

Use neutral queries based on the problem, workflow, category, incumbent method, protocol, and target user. Then use:

- official integration and migration docs;
- issues or discussions where users compare options;
- ecosystem directories and package metadata;
- independent engineering evaluations;
- project-name-plus-alternative searches as a secondary check only.

Confirm each candidate still exists, serves the relevant use case, and has a current product or maintained project. Avoid padding the list.

## Selection rule

Choose three to six representative options by default. Include category diversity before near-duplicates. For every included option, be able to state:

> Users choose this instead when **[condition]** matters more than **[tradeoff]**.

Remove a candidate if this sentence is vague or unsupported.

## Comparison matrix

Start with decision-relevant basics:

- positioning and target user;
- source availability and license;
- business model and community/commercial boundary;
- SaaS, self-hosted, hybrid, and deployment topology;
- time-to-value and learning cost;
- functional coverage and maturity;
- extensibility, API, integrations, and portability;
- community, governance, and maintenance trajectory;
- operational burden and support;
- vendor lock-in and secondary-development potential;
- fit for individuals, small teams, and larger organizations;
- principal strengths, limitations, and uncertainty.

Then add domain-specific dimensions that can change the decision. Examples:

- database: consistency, query compatibility, HA, scaling, backup/recovery;
- LLM/agent: model support, workflows, tools, MCP, RAG, memory, evaluation, observability, multi-agent;
- DevOps: CI/CD, Kubernetes, GitOps, IaC, secrets, rollback, policy;
- observability: metrics, logs, traces, profiles, alerting, storage, retention;
- security: detection surface, response workflow, false-positive control, policy, auditability;
- developer tooling: IDE/CLI coverage, language support, latency, offline use, customization, team governance.

Avoid one unexplained score per product. Use concise evidence-based descriptions, then discuss decisive nuances below the table.

## Fairness checks

- Compare current stable capabilities, not one product's roadmap against another's released feature.
- Match editions and deployment models.
- Separate free, open-source, hosted, and enterprise offerings.
- Treat vendor benchmarks as claims unless independently supported.
- State when evidence quality differs across products.
- Give competitors credit where they are the better choice.
