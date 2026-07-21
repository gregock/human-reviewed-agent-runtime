# Validation

This document defines how the Human-Reviewed Agent Runtime case study is reviewed before publication. It separates private-runtime validation, public repository consistency validation, synthetic scenario review, and claims that are not independently proven publicly.

## Validation Scope

There are four distinct validation scopes:

1. **Private-runtime validation.** Real implementation work, operational checks, and internal review that remain private.
2. **Public repository consistency validation.** Checks that this public documentation and evidence package is internally consistent and safety-bounded.
3. **Synthetic scenario review.** Review of public-safe illustrative scenarios to ensure they are clearly synthetic and aligned with the documented architecture.
4. **Non-publicly proven properties.** Capabilities that may exist in the private system but are not independently validated by this repository.

## Review Goal

The goal is to make the repository credible, safe to publish, and honest about maturity.

This repository should not imply that the private runtime is a finished autonomous platform or that the public artifact proves hidden implementation properties. It should show a real architecture, bounded evidence model, and disciplined public documentation.

## Claim Status

| Claim | Public status | Validation standard |
| --- | --- | --- |
| The runtime is local-first | implemented in the private runtime | Keep details generic; do not publish host paths or configuration |
| The runtime uses controlled ingress | implemented in the private runtime | Describe approved-channel handling without private identity details |
| The runtime includes routing and retrieval | implemented in the private runtime | Explain behavior without private data or source excerpts |
| Memory is treated as continuity, not proof | documented architecture | Demonstrate with synthetic public illustration |
| Current facts require fresh evidence | documented architecture | Demonstrate with synthetic public illustration |
| Sensitive or external actions require review | implemented in the private runtime; documented architecture | Explain boundary and illustrate it synthetically |
| Planning and policy components drive every runtime decision | active design work | Do not present as complete enforcement |
| Persistence, audit storage, retries, or idempotency are proven publicly | not independently validated by this repository | Remove or qualify any stronger claim |

## Private-Runtime Validation

The private system may be validated internally through implementation review, runtime testing, operational checks, or human workflow review. That validation is not published here.

This repository may describe those areas only at a public-safe level and only with explicit evidence limits.

## Public Repository Consistency Validation

The public repository validates:

- required documentation, manifest entries, diagrams, and scenarios exist;
- internal Markdown links resolve;
- Mermaid blocks are properly closed;
- synthetic scenarios are explicitly marked synthetic;
- required repository classification and boundary statements are present;
- the claim-evidence matrix uses recognized status categories;
- prohibited tracked runtime artifacts are absent.

The canonical command is:

```bash
python -m scripts.check
```

## Synthetic Scenario Review

Synthetic scenarios are reviewed for:

- clear synthetic labeling;
- alignment with documented architecture;
- explicit distinction between memory, retrieved evidence, and authority;
- explicit distinction between current and stale evidence;
- explicit limitation that the scenario illustrates behavior but does not prove runtime enforcement;
- absence of real prompts, logs, identifiers, contacts, credentials, or runtime outputs.

## What Is Not Independently Proven Publicly

This repository does not independently prove:

- persistent state;
- event or audit history;
- executable approval enforcement;
- retry or idempotency behavior;
- bounded tool execution;
- model-provider isolation;
- production security properties.

Those claims must stay qualified even when they reflect real private design or implementation.

## Recruiter Review Standard

A reviewer should be able to understand:

- what problem the runtime solves;
- why evidence, freshness, and review boundaries matter;
- how the system distinguishes memory, evidence, and authority;
- which claims describe implemented private foundations;
- which claims are documented architecture or active design work;
- what the public repository validates on its own.

If the repository does not make those points clear, it needs more work before publication.
