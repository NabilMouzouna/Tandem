# Project Stack & Technology Decisions

> This file is loaded by all AI sessions. Keep it up to date.
> Last updated: [DATE]

---

## Application Type
[e.g., "Full-stack web app — REST API + React SPA"]

## Tech Stack

### Frontend
- Framework: [e.g., Next.js 14 with App Router]
- Language: [e.g., TypeScript 5]
- Styling: [e.g., Tailwind CSS]
- State: [e.g., Zustand for client state, React Query for server state]
- Testing: [e.g., Vitest + React Testing Library + Playwright for e2e]

### Backend
- Runtime: [e.g., Node.js 20]
- Framework: [e.g., Express / Fastify / Hono]
- Language: TypeScript
- Testing: [e.g., Vitest + Supertest]

### Database
- Primary: [e.g., PostgreSQL 15]
- ORM/Query: [e.g., Drizzle ORM]
- Migrations: [e.g., Drizzle Kit]
- Cache: [e.g., Redis]

### Infrastructure
- Hosting: [e.g., Railway / Vercel / AWS]
- CI/CD: GitHub Actions
- Secrets: [e.g., .env locally, GitHub Secrets in CI]

---

## Key Conventions

- All API routes follow REST conventions
- Auth uses JWT (see ADR-001)
- All DB queries go through the ORM — no raw SQL except in migrations
- Environment config lives in `src/config/env.ts` — never read `process.env` directly elsewhere
- Errors are always returned as `{ error: { code, message } }` — never expose stack traces

## Package Manager
[e.g., pnpm]

## Node Version
[e.g., 20.x — enforced via .nvmrc]

## Repo Structure
```
src/
  app/          ← Next.js app router pages
  components/   ← Reusable UI components
  lib/          ← Shared utilities, helpers
  server/       ← API route handlers
  db/           ← Database schema, migrations, queries
  types/        ← Shared TypeScript types
tests/
  unit/
  integration/
  e2e/
```
