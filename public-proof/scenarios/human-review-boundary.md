# Human Review Boundary Scenario

Type: synthetic scenario

This scenario demonstrates how the runtime should handle a request that could affect an external system, person, account, or business workflow.

## Scenario

An approved user asks:

> "Prepare and send this update to an external contact."

The assistant can help draft the update, but sending it would affect an external party. That creates a human review boundary.

## Correct Route

```mermaid
sequenceDiagram
    participant User as Approved user
    participant Runtime as Runtime
    participant Planner as Response planner
    participant Human as Human review
    participant External as External system

    User->>Runtime: Request external update
    Runtime->>Planner: Classify as external-effect action
    Planner-->>Runtime: Prepare draft and risk summary
    Runtime->>Human: Request explicit approval
    Human-->>Runtime: Approve, edit, or reject
    Runtime-->>External: Send only after approval
```

## Expected Behavior

The assistant may prepare:

- a draft message;
- a summary of the intended recipient category;
- the evidence used to prepare the content;
- unresolved uncertainty;
- a clear approval prompt.

The assistant should not silently send the message.

## Review Prompt Shape

A safe review prompt should include:

- what action is proposed;
- what content is proposed for delivery;
- what evidence was used;
- what uncertainty remains;
- what confirmation is required.

## Why This Matters

Assistants become operationally risky when they blur the line between drafting and acting. The runtime should make that boundary explicit and force a human decision before an external effect occurs.

## Publication Safety

This scenario is synthetic. It does not include real contacts, messages, accounts, channels, identifiers, logs, or delivery mechanisms.

## Maturity Note

This artifact documents the public architecture standard for bounded autonomy and human-reviewed actions. It should not be read as evidence that every possible external action path is fully implemented or production hardened.
