# Evidence Manifest

This manifest tracks the public-safe evidence artifacts used in the Human-Reviewed Agent Runtime portfolio.

It exists to keep public claims disciplined. Each artifact should make clear what it demonstrates, how it was transformed, and why it is safe to publish.

## Promotion Rule

If a source cannot be sanitized cleanly, do not publish it. Convert the lesson into a synthetic scenario or leave it out.

## Required Fields

Each evidence artifact should specify:

- artifact path;
- evidence type;
- source category;
- transformation rule;
- redaction rule;
- behavior demonstrated;
- verification method;
- maturity note.

## Artifacts

| Artifact | Evidence type | Source category | Transformation | Redaction | Demonstrates | Verification | Maturity note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `public-proof/scenarios/evidence-gating.md` | Synthetic scenario | Private orchestration and retrieval design | Converted into a generic current-status workflow | Removed real process names, source names, prompts, logs, and runtime state | Fail-closed behavior when current evidence is missing | Manual review against safety checklist and architecture docs | Documents intended orchestration standard; planning integration remains active work |
| `public-proof/scenarios/human-review-boundary.md` | Synthetic scenario | Private action-boundary design | Converted into a generic external-update workflow | Removed real contacts, channels, accounts, content, identifiers, and delivery details | Human review before external or sensitive action | Manual review against safety checklist and orchestration docs | Documents bounded-autonomy standard, not a claim of full production hardening |

## Verification Checklist

Before adding an artifact to this manifest:

- confirm it contains no secrets, credentials, private identifiers, logs, backups, raw memories, or real conversations;
- confirm examples are labeled synthetic unless they are explicitly redacted design notes;
- confirm claims match the implementation maturity described in the README and architecture docs;
- confirm links resolve inside this repository;
- confirm the artifact explains an engineering behavior, not just a marketing claim.
