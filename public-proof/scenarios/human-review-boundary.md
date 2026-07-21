# Human Review Boundary Scenario

Type: synthetic public illustration

This scenario demonstrates how the runtime should handle a request that could affect an external system, person, account, or business workflow.

## Scenario

An approved user asks:

> "Prepare and send this update to an external contact."

The assistant can help draft the update, but sending it would affect an external party. That creates a human-review boundary.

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
    Human-->>Runtime: Approve, edit, reject, or cancel
    Runtime-->>External: Send only after approval
```

## Expected Behavior

The assistant may prepare:

- a draft message;
- evidence references used to prepare the content;
- unresolved uncertainty;
- a clear approval scope;
- a review prompt with approve, edit, reject, or cancel options.

The assistant should not silently send the message.

## Review Contract Shape

Where supported by the private design and current public docs, a reviewed action should include:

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

## Why This Matters

Assistants become operationally risky when they blur the line between drafting and acting. The runtime should make that boundary explicit and force a human decision before an external effect occurs.

## Publication Safety

This scenario is synthetic. It does not include real contacts, messages, accounts, channels, identifiers, logs, or delivery mechanisms.

## Limitation

This is a synthetic public illustration, not a runtime trace. It documents the review boundary but does not independently validate enforcement, persistence, or audit storage.
