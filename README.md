# Human-Reviewed Agent Runtime

`A public-safe architecture and system-design case study, not a runnable copy of the private runtime.`

This repository documents selected design principles, orchestration boundaries, and synthetic review scenarios derived from a private system called Celeste OS. It is a public portfolio artifact, not an independently deployable or independently validating copy of the private runtime.

## Repository Classification

This repository is intentionally limited to:

- documented architecture;
- synthetic public illustration;
- active design work;
- public consistency validation for the published artifact.

It does not independently reproduce or validate:

- persistent state;
- event or audit storage;
- executable approval enforcement;
- tool integrations;
- model-provider integrations;
- retry or idempotency controls;
- production security properties.

Where the private system implements a capability, this repository describes that capability at a public-safe level. Where the public repository only illustrates or documents a capability, the evidence level is stated explicitly.

## Problem

Useful assistants need more than fluent answers. In real workflows they must separate memory from evidence, prefer authoritative sources, recognize when information is stale or insufficient, and stop for human review before actions that could affect people, accounts, or external systems.

This case study focuses on that operating layer: how an assistant decides what it knows, what it needs to verify, what it is allowed to propose, and when it must fail closed.

## What This Repository Validates

- The public documentation package is internally consistent.
- Synthetic scenarios are labeled and bounded as synthetic public illustrations.
- Manifest references, Markdown links, and Mermaid blocks are checked.
- Claim-status language stays within recognized public evidence categories.
- Prohibited tracked runtime artifacts are absent from the public repository.

It does not validate the private runtime itself.

## Public Validation

Run the canonical public validation command:

```bash
python -m scripts.check
```

This runs the public repository unittest suite and the public evidence-package validator. It verifies the published documentation, synthetic scenarios, manifest references, claim-status language, Markdown links, diagrams, and tracked-artifact boundaries.

It does not validate or reproduce the private runtime, private persistence, executable approval enforcement, integrations, or production security or operational behavior.

## Evidence Levels

Use these labels when reading the repository:

- `implemented in the private runtime`: described from the real private system, but not reproduced here.
- `documented architecture`: a public design statement about system shape or intended control flow.
- `synthetic public illustration`: a fictionalized scenario that demonstrates a decision boundary.
- `active design work`: an area still being refined or integrated in the private system.
- `not independently validated by this repository`: a claim this repository does not prove on its own.

## Repository Map

- [Architecture](docs/architecture.md) explains the public system shape, evidence classes, and maturity boundary.
- [Orchestration](docs/orchestration.md) explains routing, evidence status, fail-closed behavior, and the human-review contract.
- [Safety boundaries](docs/safety-boundaries.md) defines what stays private and which artifacts are prohibited from publication.
- [Validation](docs/validation.md) separates private-runtime validation from public repository consistency validation.
- [Claim-evidence matrix](docs/claim-evidence.md) maps major capabilities to public evidence and limitations.
- [Public proof](public-proof/README.md) indexes the synthetic scenarios and evidence manifest.

## Runtime Shape

At a public-safe level, the documented architecture is organized around these responsibilities:

1. Controlled message ingress receives a request from an approved channel.
2. Intent and policy analysis classifies the request, expected evidence, and risk level.
3. Retrieval gathers candidate context from permitted sources.
4. Evidence assessment decides whether the available context is sufficient, stale, conflicting, or missing.
5. Response planning chooses between answering, clarifying, refusing, or preparing a reviewed action.
6. Human review remains the boundary for actions that affect external systems or sensitive workflows.

These responsibilities are documented architecture in this repository. The underlying private system implements parts of this model, but the deployable runtime remains private and is not independently validated here.

## Public Evidence

The public evidence package includes:

- [Architecture documents](docs/architecture.md), which are documented architecture.
- [Orchestration notes](docs/orchestration.md), which combine documented architecture and active design work.
- [Synthetic scenarios](public-proof/README.md), which are synthetic public illustrations of evidence gating and human review.
- [Validation notes](docs/validation.md), which define what the public repository validates and what it does not.
- [Claim-evidence matrix](docs/claim-evidence.md), which keeps capability claims tied to explicit public evidence and limitations.

## My Role

I designed and developed the underlying workflow concepts, orchestration boundaries, evidence handling approach, human-review process, safety rules, and validation model for the private system that this case study is derived from.

The deployable implementation remains private. This repository is the public-safe architecture and evidence package for that work.

## AI-Assisted Development

I use AI for architecture exploration, implementation support, debugging, validation design, documentation, and iteration.

I remain responsible for:

- requirements;
- architecture;
- authority boundaries;
- safety decisions;
- validation;
- public and private boundary decisions;
- accepting or rejecting generated changes.

## What Is Not Included

This repository does not include:

- secrets, tokens, credentials, or environment files;
- private conversations, memories, logs, backups, or raw runtime outputs;
- databases, execution histories, exports, dumps, or session artifacts;
- private tool integrations or model-provider integrations;
- runnable enforcement for approval boundaries, retries, idempotency, or audit storage.

## Source Boundary

The private source repository remains the operational source of truth. Every public claim here should resolve to one of four things: documented private implementation, documented architecture, synthetic public illustration, or an explicit active-work note. If a claim cannot be stated honestly at one of those evidence levels, it should not appear in this repository.

## License

This repository is available for portfolio review and professional evaluation under the [Portfolio Evaluation License](LICENSE). It is not open source and may not be used in production, redistributed, or incorporated into another project without prior written permission.
