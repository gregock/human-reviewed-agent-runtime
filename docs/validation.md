# Validation

This document defines how the Human-Reviewed Agent Runtime portfolio should be reviewed before publication. It separates implemented foundations, architectural standards, public-safe evidence, and remaining validation work.

## Review Goal

The goal of validation is to make sure the repository is credible, safe to publish, and honest about maturity.

This repository should not imply that the private runtime is a finished autonomous platform. It should show that the system has a working assistant foundation and a clear architecture for grounded retrieval, bounded autonomy, and human-reviewed actions.

## Claim Status

| Claim | Public status | Validation standard |
| --- | --- | --- |
| The runtime is local-first | Supported as an architectural and implementation foundation | Keep details generic; do not publish host paths or operational configuration |
| The runtime uses controlled ingress | Supported as implementation foundation | Describe as approved-channel handling, not private identity details |
| The runtime includes routing and retrieval | Supported as implementation foundation | Explain behavior without source excerpts or private data |
| Memory is treated as continuity, not proof | Supported as design principle and safety standard | Demonstrate with synthetic scenarios |
| Current facts require fresh evidence | Supported as orchestration standard | Demonstrate with evidence-gating scenario |
| Sensitive or external actions require review | Supported as bounded-autonomy standard | Demonstrate with human-review scenario |
| Planning and policy components drive every runtime decision | Do not claim as complete | State that some planning components are still being integrated |
| The system is production-ready or fully autonomous | Do not claim | Remove or rewrite if found |

## Implemented Foundations

The public portfolio can safely say that the private implementation includes:

- message handling through a controlled channel;
- request routing across multiple behavior paths;
- retrieval of local context and source-backed material;
- local inference and fallback handling;
- deterministic guardrails for unsupported or insufficient evidence;
- documentation of source authority, freshness, and review boundaries.

These claims should remain high-level. The public repo should not expose private filenames, runtime paths, account identifiers, logs, credentials, or raw source excerpts.

## Active Work

The portfolio should be explicit that some components are still evolving:

- planning and policy classification are being integrated into the active decision path;
- evidence evaluation should continue moving from heuristic handling toward more explicit decision objects;
- public proof should remain synthetic or redacted until each artifact passes the publication checklist;
- behavior claims should be updated only when implementation and review evidence support them.

## Public Evidence Coverage

| Behavior | Current public artifact | Coverage |
| --- | --- | --- |
| Evidence gating | `public-proof/scenarios/evidence-gating.md` | Synthetic scenario shows fail-closed behavior when current evidence is missing |
| Human review boundary | `public-proof/scenarios/human-review-boundary.md` | Synthetic scenario shows approval before external action |
| Publication safety | `docs/safety-boundaries.md` | Policy defines exclusions, redaction, claim discipline, and pre-publication checks |
| Architecture overview | `docs/architecture.md` | Diagram and component model explain the public system shape |
| Orchestration model | `docs/orchestration.md` | Lifecycle, routing order, decision matrix, fallback, and fail-closed behavior |

## Pre-Publish Checks

Before committing or publishing, run a formatting check and a repository-wide content review for unfinished markers, secrets, credentials, private identifiers, local paths, logs, backups, and runtime data.

Safety-policy references to excluded material are acceptable. Real exposed values are not.

Also review:

- every internal Markdown link resolves;
- every public scenario is labeled synthetic unless it is a redacted design note;
- every strong claim has either a public artifact or a maturity note;
- no private source material is copied directly;
- no operational status is presented as current unless it is intentionally public and verified.

## Recruiter Review Standard

A recruiter or technical reviewer should be able to understand:

- what problem the runtime solves;
- why the architecture is more disciplined than a simple chatbot;
- where evidence, memory, fallback, and human review fit into the system;
- which behaviors are implemented foundations;
- which behaviors are architectural standards still being integrated;
- why the public repository is intentionally curated rather than a deployable copy.

If a reviewer cannot understand those points from the README and docs, the portfolio needs more clarification before publication.

## Residual Risks

The main residual risks are:

- overstating maturity by describing intended policy behavior as fully implemented behavior;
- including too much private operational shape in examples;
- publishing evidence without enough transformation context;
- leaving the repository as documentation-only without enough public proof artifacts;
- using the project name or language in a way that implies an operating system or autonomous platform.

The current mitigation is to keep the public title focused on the actual value: human-reviewed agent runtime architecture.
