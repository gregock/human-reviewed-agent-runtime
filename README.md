# Human-Reviewed Agent Runtime

A public-safe architecture case study for local-first, evidence-grounded, human-reviewed agent workflows.

This repository presents the public portfolio edition of a private assistant runtime. It is designed to show the engineering decisions behind a practical agent system without exposing private data, operational credentials, personal context, or business-specific runtime material.

## Problem

Useful assistants need more than a chat interface. In real workflows, they must separate memory from evidence, route requests through bounded capabilities, avoid acting on stale or unsupported context, and keep humans in control before external actions happen.

This project focuses on that operating layer: how an assistant decides what it knows, what it needs to verify, what it is allowed to do, and when it should refuse or ask for review.

## What This Demonstrates

- Local-first assistant architecture for private operational workflows.
- Evidence-aware routing that distinguishes authoritative sources, memory, fallback knowledge, and missing evidence.
- Bounded autonomy with human review before sensitive or external actions.
- Retrieval rules that treat freshness, ownership, and source authority as part of the answer path.
- Fail-closed behavior when current or authoritative evidence is unavailable.
- Public-safe documentation practices for presenting private systems without leaking sensitive implementation details.

## Repository Map

Start here:

- [Architecture](docs/architecture.md) explains the public system shape, components, evidence classes, and maturity boundary.
- [Orchestration](docs/orchestration.md) explains request routing, evidence status, fallback behavior, and human review.
- [Safety boundaries](docs/safety-boundaries.md) defines what must stay private and how public artifacts are redacted.
- [Validation](docs/validation.md) separates implemented foundations from architectural standards and active work.
- [Public proof](public-proof/README.md) indexes the synthetic scenarios and evidence manifest.

## Runtime Shape

At a public-safe level, the runtime is organized around these responsibilities:

1. Controlled message ingress receives a request from an approved channel.
2. Intent and policy analysis classifies the request, expected evidence, and risk level.
3. Retrieval gathers candidate context from permitted sources.
4. Evidence assessment decides whether the available context is sufficient, stale, conflicting, or missing.
5. Response planning chooses between answering, asking a clarification, refusing, or preparing a reviewed action.
6. Human review remains the boundary for actions that affect external systems or sensitive workflows.

The private implementation includes a working assistant foundation with message handling, routing, retrieval, local inference, fallback behavior, and operational guardrails. Some planning components are still being integrated into the active decision path, so this portfolio presents the architecture honestly as an evolving system rather than a finished autonomous platform.

## Design Principles

**Evidence before inference.** The assistant should not treat plausible language as proof. When a request depends on current, private, or authoritative information, the runtime must look for grounded evidence before answering.

**Memory is continuity, not truth.** Long-term context can help preserve continuity, but it should not outrank source-backed evidence or become an implicit permission system.

**Autonomy stays bounded.** The system can prepare, classify, retrieve, draft, and recommend. Actions that affect people, accounts, business operations, or external tools require explicit human control.

**Freshness matters.** Some answers degrade quickly. The runtime should treat current facts, operational status, and changing external information differently from stable background knowledge.

**Failure should be explicit.** When evidence is missing or insufficient, the assistant should say so instead of inventing a confident answer.

## Public Evidence

The public evidence set is built from curated, public-safe artifacts that demonstrate the system:

- [Architecture documents](docs/architecture.md) with private details removed.
- [Orchestration notes](docs/orchestration.md) that explain routing, evidence status, fallback, and review boundaries.
- [Synthetic scenarios](public-proof/README.md) that show evidence gating and human review without using real prompts, tokens, logs, or operational context.
- [Validation notes](docs/validation.md) that distinguish implemented behavior from design intent and active work.

## What Is Not Included

This is not a clone, fork, or deployable copy of the private runtime. It does not include:

- Secrets, tokens, credentials, environment files, or production configuration.
- Private conversations, memories, personal records, logs, backups, or raw runtime outputs.
- Business-sensitive data, client information, operational identifiers, or host-specific paths.
- Automation code that could expose private workflows or security boundaries.

## Portfolio Relevance

This project is intended to show applied systems engineering work in AI-assisted operations:

- designing practical agent workflows instead of generic demos;
- translating messy real-world requirements into explicit runtime boundaries;
- building with privacy, traceability, and review as first-class constraints;
- documenting a private system in a way that is credible, inspectable, and safe to publish.

## Source Boundary

The private source repository remains the operational source of truth. This public repository is a curated portfolio artifact. Every public claim should be traceable to private implementation, private documentation, or intentionally synthetic examples, but only after redaction and safety review.
