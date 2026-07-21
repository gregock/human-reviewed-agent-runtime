# Architecture

This document describes the public-safe architecture of the Human-Reviewed Agent Runtime. It is documented architecture for a private system, not a runnable copy of that system.

## Architectural Goal

The core design constraint is simple: the assistant should not treat a fluent response as sufficient evidence.

The architecture separates four concerns that are often blurred together in lightweight chatbot implementations:

- conversation handling;
- policy and intent analysis;
- evidence retrieval and freshness assessment;
- response or action planning under human control.

That separation is a documented architecture choice. Parts of it are implemented in the private runtime, while other parts remain active design work or are not published here.

## Public System View

```mermaid
flowchart TD
    A["Approved message channel"] --> B["Ingress and identity gate"]
    B --> C["Intent and policy analysis"]
    C --> D["Capability router"]

    D --> E["Authoritative sources"]
    D --> F["Context memory"]
    D --> G["Fallback knowledge"]
    D --> H["Tool or action request"]

    E --> I["Evidence assessment"]
    F --> I
    G --> I
    H --> J["Human review boundary"]

    I --> K{"Evidence sufficient?"}
    K -->|Yes| L["Draft answer or recommendation"]
    K -->|No| M["Clarify, refuse, or request current evidence"]

    L --> N{"External or sensitive effect?"}
    N -->|No| O["Respond"]
    N -->|Yes| J
    J --> P["Approved action or no action"]
```

## Main Components

**Ingress and identity gate.** Documented architecture. Receives messages from an approved channel and rejects unsupported or unauthorized entry points before deeper processing.

**Intent and policy analysis.** Documented architecture with active design work. Classifies risk, evidence needs, freshness requirements, and whether review is required.

**Capability router.** Implemented in the private runtime at a high level. Sends requests toward retrieval, deterministic handling, fallback response, or action preparation.

**Evidence retrieval.** Implemented in the private runtime at a high level. Collects candidate context from permitted sources and treats source classes differently by authority and freshness.

**Evidence assessment.** Documented architecture and active design work. Decides whether available context is sufficient, stale, conflicting, weak, or missing.

**Response planning.** Documented architecture and active design work. Chooses between answering, clarifying, refusing, or preparing a reviewed action.

**Human review boundary.** Implemented in the private runtime as a real workflow concept. This repository documents the boundary but does not independently validate every enforcement path.

## Evidence Classes

The public case study uses these source categories:

| Evidence class | Purpose | Runtime treatment | Evidence level |
| --- | --- | --- | --- |
| Authoritative evidence | Stable or owner-approved source of truth | Highest priority when relevant and current | documented architecture |
| Retrieved current evidence | Information that can change over time | Requires freshness checks before use | documented architecture |
| Memory or prior conversation | Continuity from prior interactions | Useful for context, not proof or permission | documented architecture |
| Fallback knowledge | General reasoning or model knowledge | Lowest authority for private or current claims | documented architecture |
| Missing or insufficient evidence | No reliable source available | Clarify, refuse, or request evidence | documented architecture |

## Control Model

The documented control model is bounded autonomy:

- the assistant can classify, retrieve, summarize, draft, and recommend;
- it can surface uncertainty instead of hiding it;
- it can prepare an action proposal for review;
- it should not silently perform sensitive or external actions;
- it should not infer permission from memory or conversational confidence.

This repository documents that model and illustrates it synthetically. It does not independently validate executable approval enforcement, bounded tool execution, or production security properties.

## Failure Modes Addressed

The architecture is designed to reduce these common failures:

- confident answers based on stale or missing evidence;
- treating memory or prior conversation as authoritative evidence;
- presenting system suggestions as system authority;
- executing or preparing risky actions without review;
- hiding uncertainty behind polished language;
- blurring the line between implemented private behavior and public design intent.

## Implementation Maturity

The private runtime includes a working assistant foundation with message handling, routing, retrieval, local inference, deterministic fallbacks, and operational guardrails.

Some planning and policy components remain active design work as they are integrated more directly into the decision path. This repository therefore mixes:

- implemented in the private runtime;
- documented architecture;
- synthetic public illustration;
- active design work.

It does not independently validate those private-runtime claims.

## Public-Safe Boundary

This document intentionally excludes:

- real user messages or private memories;
- credentials, tokens, environment values, hostnames, local paths, and runtime logs;
- business-sensitive source material;
- event storage, audit history, or persistence internals;
- private tool or model-provider integration details.

The goal is to preserve the engineering substance of the design while keeping the deployable runtime private.
