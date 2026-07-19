# Safety Boundaries

This document defines the publication boundary for the Human-Reviewed Agent Runtime portfolio. Its purpose is to preserve the engineering value of the private runtime while preventing disclosure of private data, operational context, credentials, or implementation details that should not be public.

## Publication Rule

Public material must explain architecture, decisions, tradeoffs, and safety behavior without exposing the private runtime itself.

Every public artifact should pass three checks:

1. It teaches a recruiter or technical reviewer something meaningful about the system.
2. It can be understood without access to private data.
3. It does not reveal secrets, personal context, business-sensitive workflows, host-specific configuration, or raw runtime outputs.

## Never Publish

The following material must stay out of this repository:

| Category | Examples | Reason |
| --- | --- | --- |
| Secrets and credentials | Tokens, passwords, API keys, session values, private keys, environment files | Direct security risk |
| Private conversations | Real user prompts, assistant replies, chat exports, personal context | Privacy and consent risk |
| Memory data | Raw memories, memory backups, continuity records, personal notes | Can reveal identity, behavior, relationships, or decisions |
| Runtime logs | Raw logs, traces, error dumps, action histories, timestamps tied to real activity | Can expose operations, accounts, and infrastructure |
| Business-sensitive data | Internal workflows, customer or vendor details, pricing, account state, operational records | Commercial and privacy risk |
| Host-specific details | Absolute local paths, machine names, IPs, process IDs, local service names | Infrastructure fingerprinting |
| Private identifiers | User IDs, chat IDs, account IDs, database IDs, document IDs | Linkability and account exposure |
| Raw source excerpts | Private code blocks, comments, filenames, or implementation details that reveal sensitive behavior | Source disclosure risk |

If an artifact requires any of this material to be understandable, it is not ready for publication. Rewrite it as a synthetic example or remove it.

## Safe To Publish

The following material is appropriate when written carefully:

- architecture diagrams with generic component names;
- public-safe explanations of routing, retrieval, fallback, and review boundaries;
- synthetic scenarios that demonstrate behavior without real data;
- redacted design notes that preserve decisions but remove operational specifics;
- validation checklists that distinguish implemented behavior from planned work;
- high-level tradeoffs, failure modes, and design rationale;
- curated evidence manifests that describe transformation and redaction steps.

## Redaction Standard

Redaction should remove meaning that identifies private people, systems, or operations while preserving the engineering lesson.

Use these transformations:

| Private material | Public replacement |
| --- | --- |
| Real person or account | "approved user", "operator", "external contact" |
| Real business process | "private operational workflow" |
| Real source name | "authoritative source" |
| Real file path | "local runtime path" |
| Real status or timestamp | "current system state" |
| Real prompt or reply | synthetic prompt with same risk shape |
| Private implementation detail | generic component name |

Do not use partial redaction that leaves enough surrounding detail to reconstruct the original material.

## Claim Discipline

Public claims must be precise about maturity.

Use:

- "the runtime is designed to..."
- "the private implementation includes..."
- "the public portfolio demonstrates..."
- "the current architecture separates..."
- "planning components are being integrated..."

Avoid:

- "fully autonomous";
- "production-ready" unless validated and publishable evidence exists;
- "secure" as a broad claim without specific controls;
- "guarantees" unless the behavior is enforced and tested;
- private runtime metrics that cannot be published safely.

When a behavior is architectural direction rather than fully active runtime behavior, say so directly.

## Evidence Handling

Every public evidence artifact should include:

- source category, not private source name;
- transformation performed;
- redaction performed;
- reason it is safe to publish;
- behavior demonstrated;
- limitation or maturity note where relevant.

Synthetic evidence is acceptable when it preserves the decision shape of the private system. It should be labeled as synthetic.

## Pre-Publication Checklist

Before committing or publishing new material, review it for:

- secrets, tokens, credentials, and environment values;
- absolute paths, hostnames, IP addresses, process IDs, and local machine details;
- real messages, memories, logs, backups, or runtime outputs;
- business-sensitive records or operational specifics;
- private identifiers or account references;
- unsupported claims about autonomy, production readiness, security, or completeness;
- unfinished markers that make the project look incomplete;
- links that point to missing files;
- examples that are not clearly synthetic or safely redacted.

## Default Decision

When in doubt, keep the private detail out and publish the design lesson instead.

The value of this repository is not raw access to the private assistant. The value is showing disciplined engineering: grounded retrieval, bounded autonomy, explicit review, traceable claims, and safe public documentation of a private operational system.
