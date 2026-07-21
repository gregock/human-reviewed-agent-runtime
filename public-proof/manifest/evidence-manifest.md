# Evidence Manifest

This manifest tracks the public-safe evidence artifacts used in the Human-Reviewed Agent Runtime case study.

It exists to keep public claims disciplined. Each artifact should make clear what it demonstrates, how it was transformed, why it is safe to publish, and what it does not validate.

## Promotion Rule

If a source cannot be sanitized cleanly, do not publish it. Convert the lesson into a synthetic public illustration or leave it out.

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
| `public-proof/scenarios/evidence-gating.md` | Synthetic public illustration | Private orchestration and retrieval design | Converted into a generic current-status workflow | Removed real process names, source names, prompts, logs, and runtime state | Distinction between memory, retrieved evidence, authoritative evidence, and fail-closed behavior when current evidence is missing | Manual review against safety checklist, architecture docs, and public validator | documented architecture plus synthetic public illustration; not independently validated by this repository |
| `public-proof/scenarios/human-review-boundary.md` | Synthetic public illustration | Private action-boundary design | Converted into a generic external-update workflow | Removed real contacts, channels, accounts, content, identifiers, and delivery details | The human-review contract and the boundary between drafting and acting | Manual review against safety checklist, orchestration docs, and public validator | documented architecture plus synthetic public illustration; not independently validated by this repository |

## Verification Checklist

Before adding an artifact to this manifest:

- confirm it contains no secrets, credentials, private identifiers, logs, backups, raw memories, or real conversations;
- confirm examples are labeled synthetic unless they are explicitly redacted design notes;
- confirm claims match the implementation maturity described in the README and docs;
- confirm links resolve inside this repository;
- confirm the artifact explains an engineering behavior, not just a marketing claim.
