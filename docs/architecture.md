# Architecture

This document describes the public-safe architecture of the Human-Reviewed Agent Runtime. It explains the system shape without exposing private source code, operational data, credentials, host paths, logs, or personal context.

## Architectural Goal

The runtime is built around one constraint: an assistant should not treat a fluent response as sufficient evidence.

The architecture separates four concerns that are often blended together in simple chatbot implementations:

- conversation handling;
- policy and intent analysis;
- evidence retrieval and freshness assessment;
- response or action planning under human control.

That separation makes the system easier to audit. Each stage can be inspected for what it is allowed to know, which sources it can use, and what it must do when evidence is missing.

## Public System View

```mermaid
flowchart TD
    A["Approved message channel"] --> B["Ingress and identity gate"]
    B --> C["Intent and policy analysis"]
    C --> D["Capability router"]

    D --> E["Authoritative sources"]
    D --> F["Context and memory"]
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

**Ingress and identity gate.** Receives messages from an approved channel and rejects unsupported or unauthorized entry points before any deeper processing happens.

**Intent and policy analysis.** Classifies the request according to risk, required source type, freshness needs, and whether a human confirmation boundary is required.

**Capability router.** Sends the request to the appropriate internal path: retrieval, deterministic handling, fallback response, or action preparation.

**Evidence retrieval.** Collects candidate context from permitted sources. The runtime treats sources differently depending on authority, freshness, and relevance.

**Evidence assessment.** Decides whether the available context is enough to answer. This stage should detect missing evidence, stale context, weak matches, and unsupported assumptions.

**Response planning.** Chooses between answering, asking a clarifying question, refusing, or preparing a human-reviewed action.

**Human review boundary.** Prevents the assistant from directly executing sensitive or external actions without explicit control by the operator.

## Evidence Classes

The public portfolio uses these source categories to explain behavior without exposing private data:

| Evidence class | Purpose | Runtime treatment |
| --- | --- | --- |
| Authoritative source | Stable or owner-approved source of truth | Highest priority when relevant and current |
| Current evidence | Information that can change over time | Requires freshness checks before use |
| Context memory | Continuity from prior interactions | Useful for context, not proof |
| Fallback knowledge | General reasoning or model knowledge | Lowest authority for private or current claims |
| Missing evidence | No reliable source available | Should trigger clarification, refusal, or evidence request |

## Control Model

The system is designed for bounded autonomy:

- The assistant can classify, retrieve, summarize, draft, and recommend.
- It can surface uncertainty instead of hiding it.
- It can prepare an action proposal for review.
- It should not silently perform sensitive or external actions.
- It should not infer permission from memory or conversational confidence.

This control model is especially important for workflows involving accounts, operational systems, private records, or anything that could affect another person or business process.

## Failure Modes Addressed

The architecture is designed to reduce these common assistant failures:

- Confident answers based on stale or missing evidence.
- Treating conversational memory as an authoritative source.
- Mixing private operational data into public documentation.
- Executing or preparing risky actions without review.
- Hiding uncertainty behind polished language.
- Blurring the line between implemented behavior and design intent.

## Implementation Maturity

The private runtime has a working assistant foundation with message handling, routing, retrieval, local inference, deterministic fallbacks, and operational guardrails.

Some planning and policy components are still being integrated into the active decision path. For that reason, this portfolio describes both implemented foundations and architectural direction, and it avoids presenting the system as a finished autonomous platform.

## Public-Safe Boundary

This document intentionally excludes:

- real user messages or private memories;
- credentials, tokens, environment variables, hostnames, local paths, and runtime logs;
- business-sensitive source material;
- private tool execution details;
- implementation-specific identifiers that are not necessary to understand the architecture.

Public artifacts should preserve the engineering substance of the system while removing anything that could expose the private runtime or the people and operations connected to it.
