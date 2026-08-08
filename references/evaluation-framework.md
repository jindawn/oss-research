# Evaluation framework

## Project health

Evaluate each dimension as `strong`, `adequate`, `weak`, or `unknown`; do not average them into a false precision score.

| Dimension | Questions |
| --- | --- |
| Maintenance trajectory | Are commits, releases, reviews, and compatibility work continuing at a cadence appropriate to the project? |
| Release discipline | Are versions, changelogs, upgrades, deprecations, and security fixes understandable? |
| Maintainer resilience | Is authority and recent work distributed? Is governance or succession visible? |
| Community | Are contribution and support paths functional? Do independent users and integrations exist? |
| Documentation | Can users evaluate, adopt, operate, upgrade, and troubleshoot without source archaeology? |
| Engineering maturity | Are boundaries, tests, compatibility, error handling, and operational concerns credible for the claimed scope? |
| Operational readiness | Are deployment, monitoring, backup, recovery, scaling, and incident paths documented and evidenced? |
| Legal/commercial stability | Are license, ownership, edition boundaries, and business incentives clear and acceptably stable? |

Calibrate to lifecycle and category. Low commit volume can mean stability; high volume can mean churn. State the observation window.

## Adoption fit

Build recommendations from constraints rather than popularity:

- required outcomes and must-have features;
- deployment, data residency, privacy, and compliance;
- existing stack and integration surface;
- team expertise and operating capacity;
- scale, latency, reliability, and support needs;
- customization and control;
- budget, time-to-value, and migration tolerance;
- exit strategy and strategic importance.

Use decision rules in the form `If [conditions], choose [option], because [evidence-backed reason].`

## Value ratings

Use one to five stars. Explain what would raise or lower the rating.

### Learning value

Consider architectural distinctiveness, code clarity, documentation, representative engineering patterns, test quality, and whether reading the source teaches transferable ideas.

### Production value

Consider functional fit, maintenance trajectory, release and security practices, operational burden, failure recovery, ecosystem, support, and evidence from production-like use. A polished demo is insufficient.

### Secondary-development value

Consider license, modularity, API stability, plugin model, testability, documentation, contribution friction, upstream governance, and the cost of carrying a fork.

### Commercial value

Rate only when the problem has plausible willingness to pay or the user asks for a business view. Consider urgency, buyer, market crowding, differentiation, distribution, service opportunity, margins, support burden, and dependence on upstream. Otherwise use `Not applicable`.

## Rating anchors

| Rating | Meaning |
| --- | --- |
| ★☆☆☆☆ | Very limited value or unacceptable risk for the evaluated purpose. |
| ★★☆☆☆ | Useful only in narrow conditions; major gaps or uncertainty. |
| ★★★☆☆ | Credible with meaningful tradeoffs; validate before commitment. |
| ★★★★☆ | Strong for the stated audience; risks are manageable and visible. |
| ★★★★★ | Exceptional evidence-backed fit with few material caveats. Use rarely. |

## Recommendation confidence

State `high`, `medium`, or `low` confidence based on evidence coverage and recency, separately from enthusiasm for the project. A negative conclusion can have high confidence; an attractive but poorly documented project can have low confidence.
