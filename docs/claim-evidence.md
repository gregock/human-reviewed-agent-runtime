# Claim-Evidence Matrix

This matrix keeps major capability claims recruiter-readable and evidence-bounded.

Recognized status categories:

- `implemented in the private runtime`
- `documented architecture`
- `synthetic public illustration`
- `active design work`
- `not independently validated by this repository`
- `not published`

| Capability | Private-system status | Public evidence | What this repository validates | Limitation |
| --- | --- | --- | --- | --- |
| Evidence gating | implemented in the private runtime; documented architecture | [Architecture](/Users/gregorioescola/code/celeste-os-portfolio/docs/architecture.md), [Orchestration](/Users/gregorioescola/code/celeste-os-portfolio/docs/orchestration.md), [Evidence gating scenario](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/scenarios/evidence-gating.md) | The public package consistently distinguishes memory, retrieved evidence, authority, freshness, and fail-closed behavior | not independently validated by this repository |
| Fail-closed behavior | implemented in the private runtime; documented architecture | [Orchestration](/Users/gregorioescola/code/celeste-os-portfolio/docs/orchestration.md), [Evidence gating scenario](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/scenarios/evidence-gating.md) | Synthetic public illustration and documentation both require refusal or clarification when evidence is insufficient | The repository does not prove runtime enforcement |
| Human review | implemented in the private runtime; documented architecture | [Orchestration](/Users/gregorioescola/code/celeste-os-portfolio/docs/orchestration.md), [Human review scenario](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/scenarios/human-review-boundary.md) | The review contract and synthetic review boundary are explicit and internally consistent | not independently validated by this repository |
| Action execution | implemented in the private runtime | [Human review scenario](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/scenarios/human-review-boundary.md) | The repository validates only the documented boundary between drafting and acting | Execution paths are not published |
| Persistence | not published | [Safety boundaries](/Users/gregorioescola/code/celeste-os-portfolio/docs/safety-boundaries.md) | The public repository excludes runtime state artifacts | No persistence implementation is present |
| Audit history | not published | [Safety boundaries](/Users/gregorioescola/code/celeste-os-portfolio/docs/safety-boundaries.md), [Evidence manifest](/Users/gregorioescola/code/celeste-os-portfolio/public-proof/manifest/evidence-manifest.md) | The repository validates publication boundaries, not live audit history | No event or audit store is included |
| Retry and idempotency | active design work | [Validation](/Users/gregorioescola/code/celeste-os-portfolio/docs/validation.md) | The claim is constrained as not independently validated by this repository | No public implementation or proof artifact |
| Tool policy | documented architecture | [Architecture](/Users/gregorioescola/code/celeste-os-portfolio/docs/architecture.md), [Safety boundaries](/Users/gregorioescola/code/celeste-os-portfolio/docs/safety-boundaries.md) | The repository validates the documented boundary that tools and external effects remain bounded by review and publication rules | It does not prove bounded tool execution |
| Model-provider isolation | active design work | [Validation](/Users/gregorioescola/code/celeste-os-portfolio/docs/validation.md) | The repository validates that no public code claims model-provider enforcement | No model integrations are published |
