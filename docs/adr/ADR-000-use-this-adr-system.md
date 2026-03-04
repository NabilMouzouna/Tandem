# ADR-000: Use This ADR System

**Date:** YYYY-MM-DD  
**Status:** accepted  
**Deciders:** Engineering Manager  
**Tags:** process

---

## Context

As a solo developer working with AI sessions across multiple conversations, decisions made in one session are invisible to future sessions. Without a record of *why* things were built a certain way, AI sessions will second-guess decisions, propose alternatives we already rejected, or accidentally contradict established patterns.

---

## Decision

We will document all significant technical decisions as Architecture Decision Records (ADRs) in `docs/adr/`. An ADR is required whenever:

- A technology, library, or framework is chosen
- A data model is defined or significantly changed
- An API contract is established
- A security mechanism is selected
- We consciously accept technical debt

ADRs are **immutable once accepted**. If a decision changes, a new ADR is written that supersedes the old one. The old ADR is updated to `status: superseded by ADR-XXX` but never deleted.

---

## Consequences

### Positive
- AI sessions can read ADRs and understand existing decisions without re-deriving them
- We avoid re-litigating the same decisions in every session
- Future debugging is easier when we know why something was built a certain way

### Negative
- Small overhead to write ADRs when making decisions
- Requires discipline to actually write them instead of just coding

### Neutral
- ADRs accumulate over time — this is expected and desirable

---

## Alternatives Considered

### Just comments in the code
Rejected because comments don't capture the *alternatives we rejected* or the *context* that drove the decision — only the outcome.

### External wiki
Rejected because it's disconnected from the codebase. ADRs live in the repo so they're always in sync with the code they describe.
