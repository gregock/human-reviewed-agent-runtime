# Orchestration

This document describes the public-safe orchestration model for the Human-Reviewed Agent Runtime. It combines implemented private concepts, documented architecture, and synthetic public illustration. It does not independently validate runtime enforcement.

## Request Lifecycle

```mermaid
sequenceDiagram
    participant User as Approved user
    participant Runtime as Runtime
    participant Policy as Intent and policy layer
    participant Retrieval as Evidence retrieval
    participant Planner as Response planner
    participant Human as Human review

    User->>Runtime: Send request
    Runtime->>Policy: Classify intent, risk, and evidence need
    Policy->>Retrieval: Request permitted context
    Retrieval-->>Policy: Return evidence candidates
    Policy->>Planner: Provide evidence status and constraints
    Planner-->>Runtime: Answer, clarify, refuse, or prepare action
    Runtime->>Human: Request review when external or sensitive effect exists
    Human-->>Runtime: Approve, edit, reject, or cancel
    Runtime-->>User: Final response or reviewed action result
```

## Routing Order

The public routing model is organized by authority and risk:

1. Identity and channel checks happen first.
2. System and safety constraints apply before retrieval or generation.
3. Intent analysis determines whether the request is informational, operational, sensitive, current, or action-oriented.
4. Retrieved authoritative evidence is preferred when the request depends on private or domain-specific truth.
5. Current evidence is required when the answer may have changed.
6. Memory or prior conversation can provide continuity, but it cannot prove facts or grant permission.
7. Fallback knowledge is allowed only when the request is low risk and does not depend on private, current, or authoritative evidence.
8. Human review is required before sensitive or external actions.
9. If evidence is missing, stale, weak, or conflicting, the runtime should clarify, refuse, or ask for a better source.

## Evidence-Gating Model

The orchestration model keeps these distinctions explicit:

| Input class | Meaning | Allowed role |
| --- | --- | --- |
| Memory or prior conversation | Continuity from earlier interaction | Context only |
| Retrieved evidence | Material brought in for the current request | Candidate support |
| Authoritative evidence | Owner-approved or source-of-truth material | Strongest basis for action or answer |
| Current evidence | Evidence whose freshness matters | Must be current enough for the request |
| Stale evidence | Previously relevant but no longer current enough | Cannot justify a current-state claim |
| Sufficient evidence | Enough support for the requested claim or action | May allow answer or reviewed proposal |
| Insufficient evidence | Missing, weak, or conflicting support | Must block confident answer or action |
| System suggestion | Draft, reasoning, or recommendation | Never authority by itself |

Synthetic scenarios in this repository illustrate these boundaries. They do not prove runtime enforcement.

## Decision Matrix

| Request type | Required behavior | Evidence level in this repository |
| --- | --- | --- |
| Stable general question | Use fallback knowledge if low risk | documented architecture |
| Private or domain-specific question | Retrieve authoritative evidence | documented architecture |
| Current status question | Verify freshness | synthetic public illustration plus documented architecture |
| Memory-based continuity question | Use memory as context only | documented architecture |
| External action request | Prepare for review | synthetic public illustration plus documented architecture |
| Sensitive workflow request | Apply policy and review boundary | documented architecture |
| Unsupported request | Avoid fabrication | documented architecture |

## Evidence Status

The runtime treats evidence as a decision object, not just text appended to a prompt.

| Evidence status | Meaning | Runtime response |
| --- | --- | --- |
| Strong | Relevant, permitted, and authoritative enough | Answer or draft recommendation |
| Fresh-required | The request depends on information that may change | Verify freshness before answering |
| Weak | Related but not sufficient | Ask clarification or state limits |
| Conflicting | Sources disagree or imply different outcomes | Surface conflict and avoid definitive answer |
| Missing | No reliable evidence available | Refuse, ask for evidence, or explain gap |

This table is documented architecture. The repository does not independently validate the private decision machinery behind it.

## Human Review Contract

Where supported by the private design and current public documentation, a reviewed action should include:

- proposed action;
- action version or immutable review snapshot;
- evidence references;
- uncertainty or unresolved information;
- approval scope;
- approve, edit, reject, or cancel controls;
- re-approval after material changes;
- prevention of stale approval reuse;
- execution result;
- expected audit record.

Evidence level for this contract:

- implemented in the private runtime: proposed action, evidence references, uncertainty framing, approval scope, approve or reject decision boundary;
- documented architecture: action version or immutable review snapshot, edit and cancel handling, re-approval after material changes, prevention of stale approval reuse, execution result shape, expected audit record;
- not independently validated by this repository: all enforcement behavior behind those controls.

This repository documents the contract honestly rather than claiming public proof of every control.

## Fallback Behavior

Fallback is useful, but deliberately constrained.

The assistant may use fallback reasoning for low-risk explanations, summaries, brainstorming, or stable general knowledge. It should not use fallback knowledge for private facts, current facts, account status, operational state, legal or financial commitments, or any answer that requires a source of truth.

Good fallback behavior:

- explains uncertainty;
- avoids inventing private facts;
- asks for evidence when needed;
- makes clear when an answer is based on general reasoning;
- refuses to turn weak context into a confident claim.

Bad fallback behavior:

- presenting memory as proof;
- treating stale evidence as current;
- inferring permission from previous conversation;
- promoting a draft suggestion to authority;
- preparing an external action without review.

## Synthetic Examples

These examples are synthetic public illustrations, not runtime proof.

| User request | Correct route | Expected behavior |
| --- | --- | --- |
| "Summarize the design principle behind this runtime." | Low-risk explanation | Answer from public documentation |
| "What did we decide about a private operational process?" | Authoritative retrieval | Use approved source or ask for it |
| "Is the current system running?" | Freshness-required retrieval | Verify current evidence before answering |
| "Send this message to an external contact." | Human review boundary | Draft and ask for explicit approval |
| "Use what you remember to confirm an account detail." | Memory-limited path | Refuse to treat memory as proof |

## Fail-Closed Rule

When the runtime cannot find enough evidence, the safe behavior is not a vague answer. It should do one of three things:

- ask for a source or clarification;
- state that the evidence is insufficient;
- refuse the request if answering would require guessing.

That rule is a documented architecture principle and an implemented private design goal. The public repository validates that the principle is stated consistently and illustrated synthetically, not that every runtime path enforces it.
