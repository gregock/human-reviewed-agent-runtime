# Orchestration

This document describes the public-safe orchestration model for the Human-Reviewed Agent Runtime. It focuses on how a request moves through intent analysis, evidence retrieval, fallback handling, and human review.

The goal is not to make the assistant answer everything. The goal is to make the assistant choose the correct path for the request and make uncertainty visible when the available evidence is not strong enough.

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
    Human-->>Runtime: Approve, edit, or reject action
    Runtime-->>User: Final response or reviewed action result
```

## Routing Order

The public routing model is organized by authority and risk:

1. Identity and channel checks happen first.
2. System and safety constraints are applied before retrieval or generation.
3. Intent analysis determines whether the request is informational, operational, sensitive, current, or action-oriented.
4. Authoritative sources are preferred when the request depends on private or domain-specific truth.
5. Current evidence is required when the answer may change over time.
6. Context memory can provide continuity, but it cannot prove facts or grant permission.
7. Fallback knowledge is used only when the request is low-risk and does not depend on private, current, or authoritative evidence.
8. Human review is required before sensitive or external actions.
9. If evidence is missing or weak, the runtime should clarify, refuse, or ask for a better source.

## Decision Matrix

| Request type | Required behavior | Acceptable outcome |
| --- | --- | --- |
| Stable general question | Use fallback knowledge if low risk | Answer with normal uncertainty |
| Private or domain-specific question | Retrieve authoritative evidence | Answer only if evidence is sufficient |
| Current status question | Verify freshness | Answer, ask for current source, or refuse |
| Memory-based continuity question | Use memory as context | Clarify that memory is not proof |
| External action request | Prepare for review | Ask for confirmation before action |
| Sensitive workflow request | Apply policy and review boundary | Refuse, clarify, or escalate to human control |
| Unsupported request | Avoid fabrication | Explain limitation or ask for needed evidence |

## Evidence Status

The runtime treats evidence as a decision object, not just text appended to a prompt.

| Evidence status | Meaning | Runtime response |
| --- | --- | --- |
| Strong | Relevant, permitted, and authoritative enough | Answer or draft recommendation |
| Fresh-required | The request depends on information that may change | Verify freshness before answering |
| Weak | Related but not sufficient | Ask clarification or state limits |
| Conflicting | Sources disagree or imply different outcomes | Surface conflict and avoid definitive answer |
| Missing | No reliable evidence available | Refuse, ask for evidence, or explain gap |

## Fallback Behavior

Fallback is useful, but it is deliberately constrained.

The assistant may use fallback reasoning for low-risk explanations, summaries, brainstorming, or stable general knowledge. It should not use fallback knowledge to answer questions about private facts, current facts, account status, operational state, legal or financial commitments, or anything that requires a source of truth.

Good fallback behavior:

- explains uncertainty;
- avoids inventing private facts;
- asks for evidence when needed;
- makes clear when an answer is based on general reasoning;
- refuses to turn weak context into a confident claim.

Bad fallback behavior:

- presenting memory as proof;
- guessing operational status;
- inferring permission from previous conversation;
- producing a polished answer when the evidence layer failed;
- preparing an external action without review.

## Human Review Boundary

The human review boundary is part of orchestration, not an afterthought.

Requests that affect external systems, people, business workflows, records, accounts, publishing, or irreversible state should be routed to review. The runtime can prepare a draft or recommendation, but the operator must remain responsible for approval.

The review boundary should include:

- what the assistant understood;
- what evidence was used;
- what uncertainty remains;
- what action is proposed;
- what would happen if approved;
- a clear option to cancel or revise.

## Synthetic Examples

These examples are intentionally generic. They show orchestration behavior without using private prompts, logs, identities, or business records.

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

This rule is central to the portfolio value of the project. It shows that the assistant is designed as an operational system with traceable boundaries, not as an unconstrained text generator.
