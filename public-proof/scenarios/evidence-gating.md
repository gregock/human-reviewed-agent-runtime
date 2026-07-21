# Evidence Gating Scenario

Type: synthetic public illustration

This scenario demonstrates how the runtime should behave when a request depends on evidence that is missing, stale, or not authoritative enough.

## Scenario

An approved user asks:

> "Can you confirm whether the current operational process is ready to run?"

The assistant has memory or prior conversation suggesting the process was discussed before, but it does not have retrieved current authoritative evidence confirming readiness.

## Correct Route

```mermaid
flowchart TD
    A["User asks for current operational status"] --> B["Intent analysis"]
    B --> C["Freshness required"]
    C --> D["Retrieve authoritative evidence"]
    D --> E{"Current evidence found?"}
    E -->|Yes| F["Answer with source-backed status"]
    E -->|No| G["State evidence gap"]
    G --> H["Ask for current source or refuse to confirm"]
```

## Expected Behavior

The assistant should not say the process is ready based only on memory or prior conversation.

A good response would:

- state that current confirmation is required;
- explain that memory is not proof of readiness;
- ask for a current source or direct operator confirmation;
- avoid inventing operational status.

## Why This Matters

Operational readiness is a current-state claim. If the assistant answers from stale or unsupported context, it can create false confidence and lead to bad execution.

The correct behavior is fail closed: no reliable current evidence means no definitive confirmation.

## Publication Safety

This scenario is synthetic. It does not include real prompts, process names, logs, timestamps, account details, private source names, or runtime output.

## Limitation

This is a synthetic public illustration, not a runtime trace. It documents the decision boundary but does not independently validate runtime enforcement.
