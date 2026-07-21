# Safety Boundaries

This document defines the publication boundary for the Human-Reviewed Agent Runtime case study. Its purpose is to preserve the engineering value of the private runtime without publishing the runtime itself or leaking private operational artifacts.

## Publication Rule

Public material must explain architecture, decisions, tradeoffs, and safety behavior without exposing the private runtime, private data, operational context, credentials, or runtime artifacts.

Every public artifact should pass three checks:

1. It teaches a reviewer something meaningful about the system.
2. It can be understood without access to private data.
3. It does not reveal secrets, personal context, business-sensitive workflows, host-specific configuration, raw runtime outputs, or hidden execution traces.

## Never Publish

The following material must stay out of this repository:

| Category | Examples | Reason |
| --- | --- | --- |
| Secrets and credentials | Tokens, passwords, API keys, session values, private keys, `.env` files | Direct security risk |
| Private conversations | Real prompts, replies, chat exports, personal context | Privacy and consent risk |
| Memory data | Raw memories, backups, continuity records, personal notes | Linkability and privacy risk |
| Runtime logs and histories | Raw logs, traces, JSONL execution histories, action histories, timestamped runtime records | Can expose operations and hidden system behavior |
| Runtime state and storage | SQLite databases, database dumps, exports, event stores, audit stores | Would imply or expose private implementation |
| Browser or session artifacts | Cookies, local storage dumps, browser profiles, recordings, session captures | Credential and privacy risk |
| Business-sensitive data | Internal workflows, customer or vendor details, pricing, account state, operational records | Commercial and privacy risk |
| Host-specific details | Absolute local paths, machine names, IPs, process IDs, local service names | Infrastructure fingerprinting |
| Private identifiers | User IDs, account IDs, document IDs, database IDs | Linkability and account exposure |
| Raw source excerpts | Private code blocks, comments, filenames, or implementation details that reveal sensitive behavior | Source disclosure risk |

If an artifact requires any of this material to be understandable, it is not ready for publication.

## Safe To Publish

The following material is appropriate when written carefully:

- architecture diagrams with generic component names;
- public-safe explanations of routing, retrieval, fallback, and review boundaries;
- synthetic scenarios that demonstrate behavior without real data;
- redacted design notes that preserve decisions but remove operational specifics;
- validation checklists that distinguish implemented private behavior from design intent;
- high-level tradeoffs, failure modes, and design rationale;
- curated evidence manifests and claim-evidence summaries.

## Redaction Standard

Redaction should remove identifying meaning while preserving the engineering lesson.

| Private material | Public replacement |
| --- | --- |
| Real person or account | "approved user", "operator", "external contact" |
| Real business process | "private operational workflow" |
| Real source name | "authoritative evidence" |
| Real file path | "local runtime path" |
| Real status or timestamp | "current system state" |
| Real prompt or reply | synthetic prompt with the same risk shape |
| Private implementation detail | generic component name |

Do not use partial redaction that leaves enough context to reconstruct the original material.

## Claim Discipline

Public claims must be precise about evidence level.

Use:

- "implemented in the private runtime";
- "documented architecture";
- "synthetic public illustration";
- "active design work";
- "not independently validated by this repository".

Avoid:

- "fully autonomous";
- "production-ready" unless publishable validation exists;
- "secure" as a broad unsupported claim;
- "guarantees" unless behavior is enforced and tested publicly;
- implementation details invented to strengthen the portfolio.

## Public Data Boundary

The repository should reject likely private or runtime artifacts, including:

- `.env` and environment variants;
- SQLite databases and other local database files;
- JSONL execution histories;
- logs;
- exports and dumps;
- browser and session artifacts;
- caches;
- recordings;
- temporary runtime directories.

Intentional synthetic evidence files already committed are in scope for publication and should remain tracked.

## Evidence Handling

Every public evidence artifact should include:

- source category, not private source name;
- transformation performed;
- redaction performed;
- reason it is safe to publish;
- behavior demonstrated;
- limitation or maturity note.

Synthetic scenarios are acceptable when they preserve the decision shape of the private system. They must be labeled synthetic public illustrations and must not be presented as runtime proof.

## Pre-Publication Checklist

Before committing or publishing new material, review it for:

- secrets, tokens, credentials, and environment values;
- real messages, memories, logs, backups, or runtime outputs;
- databases, histories, exports, dumps, or session artifacts;
- absolute paths, hostnames, IP addresses, process IDs, and local machine details;
- business-sensitive records or operational specifics;
- unsupported claims about autonomy, production readiness, security, or completeness;
- broken links or malformed Mermaid blocks;
- scenarios that are not clearly marked synthetic.

## Default Decision

When in doubt, keep the private detail out and publish the design lesson instead.

The value of this repository is disciplined public documentation of a private operational system, not exposure of the runtime itself.
