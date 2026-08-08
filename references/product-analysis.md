# Product intelligence

Analyze the project as a product and operating dependency, not just a codebase.

## Product model

Establish:

- target users, buyers, operators, and beneficiaries;
- primary workflows and time-to-first-value;
- product forms: library, CLI, desktop, server, SaaS, control plane, protocol, platform, or hybrid;
- core capabilities and meaningful non-goals;
- deployment and data-flow models;
- extension surfaces: APIs, SDKs, plugins, events, protocols, templates, and integrations;
- compatibility constraints and technical-stack coupling;
- upgrade, backup, recovery, observability, and support expectations.

Verify decision-critical capabilities in source, API references, examples, or operational documentation. A roadmap item is not a current feature.

## Adoption costs

Evaluate separately:

- learning and conceptual change;
- initial setup and integration;
- data migration and validation;
- customization or extension work;
- ongoing infrastructure and operations;
- upgrades and compatibility testing;
- incident response and support;
- exit or replacement cost.

## Open-source and commercial relationship

When applicable, map:

- community versus commercial ownership and governance;
- license and contributor model;
- hosted, enterprise, support, and marketplace revenue;
- features, scale, security, or governance reserved for paid editions;
- open-core boundaries and whether core workflows remain viable without proprietary services;
- trademark, telemetry, hosted-control-plane, or account dependencies;
- history of license, pricing, or edition changes.

Do not equate source availability with low lock-in.

## Lock-in and portability

Assess lock-in across independent dimensions:

- **data** — documented export, open formats, completeness, and restore path;
- **workflow** — proprietary definitions, automation, dashboards, prompts, or policies;
- **integration** — standard protocols versus vendor-specific APIs;
- **operations** — dependence on a hosted control plane, operator, or proprietary component;
- **skills** — specialized knowledge and certification required;
- **license** — restrictions on modification, hosting, redistribution, or competing services;
- **ecosystem** — whether extensions work elsewhere.

Low lock-in requires a credible exit path, not just self-hosting.

## Usability and operability

Distinguish developer experience from production operations. A five-minute demo may coexist with difficult upgrades, scaling, backup, high availability, security hardening, or debugging. State which lifecycle stages are evidenced and which are unknown.
