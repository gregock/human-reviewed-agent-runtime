# Public Proof

This folder contains public-safe evidence for the Human-Reviewed Agent Runtime portfolio.

The purpose of this folder is to make the architecture inspectable without publishing the private runtime, real conversations, memories, logs, credentials, or operational records.

## Evidence Types

The portfolio uses three evidence types:

| Type | Description | Publication rule |
| --- | --- | --- |
| Synthetic scenario | A fictional example shaped like a real system decision | Must be labeled synthetic |
| Redacted design note | A private design decision rewritten without sensitive detail | Must remove all identifiers and operational specifics |
| Validation note | A check that distinguishes implemented behavior from design intent | Must avoid unverifiable claims |

## Current Artifacts

| Artifact | Type | Demonstrates |
| --- | --- | --- |
| [Evidence gating scenario](scenarios/evidence-gating.md) | Synthetic scenario | How the runtime avoids answering when evidence is weak or missing |
| [Human review boundary scenario](scenarios/human-review-boundary.md) | Synthetic scenario | How external or sensitive actions are routed to explicit review |
| [Evidence manifest](manifest/evidence-manifest.md) | Manifest | How artifacts are classified, transformed, and verified before publication |

## Review Standard

Every artifact in this folder should answer five questions:

1. What behavior does it demonstrate?
2. What source category inspired it?
3. What was transformed or redacted?
4. Why is it safe to publish?
5. What limitation or maturity note should a reviewer know?

If an artifact cannot answer those questions cleanly, it should not be published.
