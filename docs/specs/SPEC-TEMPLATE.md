# SPEC-XXX: [Feature Name]

**Status:** draft | approved | in-development | done  
**Author:** [Architect / Designer session]  
**Approved by:** Engineering Manager  
**Date:** YYYY-MM-DD  
**Spawns tickets:** TASK-XXX, TASK-XXX, TASK-XXX

---

## Problem Statement

[What user problem does this solve? Why does it matter?  
1-3 sentences. Be specific about who the user is and what they can't do today.]

---

## User Stories

```
As a [user type]
I want to [do something]
So that [I get this value]
```

---

## Functional Requirements

[What the system must do. Numbered for reference in tickets.]

1. [Requirement 1]
2. [Requirement 2]
3. [Requirement 3]

## Non-Functional Requirements

- **Performance:** [e.g., "API response < 200ms at p99"]
- **Security:** [e.g., "Only authenticated users can access X"]
- **Accessibility:** [e.g., "All interactive elements keyboard accessible"]
- **Scale:** [e.g., "Must support 1000 concurrent users"]

---

## System Design

[How will this be built? High-level architecture.  
Include diagrams as ASCII or reference external files.]

### API Endpoints

```
POST /api/[resource]
  Body: { ... }
  Response: { ... }
  Errors: 400, 401, 422

GET /api/[resource]/:id
  Response: { ... }
  Errors: 401, 404
```

### Data Model

```sql
-- New tables or schema changes required
CREATE TABLE example (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at timestamptz DEFAULT now()
);
```

### UI Screens

[List the screens/states needed. Reference mockup files if available.]

1. [Screen 1] — `docs/specs/SPEC-XXX-screen-1.html`
2. [Screen 2] — [description if no mockup]

---

## Out of Scope

[What we explicitly are NOT building in this spec.]

---

## Open Questions

> Questions that must be answered before tickets can be written

- [ ] [Question 1] — owner: Engineering Manager
- [ ] [Question 2] — owner: Architecture session
