# Public Proof

This folder contains public-safe evidence for the Human-Reviewed Agent Runtime case study.

These artifacts are public evidence for the documentation package, not independent proof of the private runtime. Synthetic scenarios illustrate decision boundaries; they do not validate runtime enforcement.

## Evidence Types

The portfolio uses three evidence types:

| Type | Description | Publication rule |
| --- | --- | --- |
| Synthetic public illustration | A fictional example shaped like a real system decision | Must be labeled synthetic |
| Redacted design note | A private design decision rewritten without sensitive detail | Must remove identifiers and operational specifics |
| Validation note | A public check that distinguishes implemented private behavior from design intent | Must avoid unverifiable claims |

## Current Artifacts

| Artifact | Type | Demonstrates |
| --- | --- | --- |
| [Evidence gating scenario](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/scenarios/evidence-gating.md) | Synthetic public illustration | How the runtime avoids answering when evidence is weak, stale, or missing |
| [Human review boundary scenario](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/scenarios/human-review-boundary.md) | Synthetic public illustration | How external or sensitive actions are routed to explicit review |
| [Evidence manifest](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/manifest/evidence-manifest.md) | Manifest | How artifacts are classified, transformed, and checked before publication |

## Review Standard

Every artifact in this folder should answer five questions:

1. What behavior does it demonstrate?
2. What source category inspired it?
3. What was transformed or redacted?
4. Why is it safe to publish?
5. What limitation or maturity note should a reviewer know?

If an artifact cannot answer those questions cleanly, it should not be published.
