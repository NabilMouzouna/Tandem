# Code Conventions & Style Guide

> All AI sessions must follow these conventions without exception.

---

## Naming

- **Files:** kebab-case (`user-auth.ts`, `login-form.tsx`)
- **Components:** PascalCase (`LoginForm`, `UserCard`)
- **Functions/variables:** camelCase (`getUserById`, `isAuthenticated`)
- **Constants:** SCREAMING_SNAKE_CASE (`MAX_RETRY_COUNT`)
- **Types/Interfaces:** PascalCase, no `I` prefix (`User`, `AuthToken`)
- **Database tables:** snake_case (`user_sessions`, `auth_tokens`)

## TypeScript

- `strict: true` — no exceptions
- No `any` — use `unknown` and narrow it
- Prefer `type` over `interface` unless you need declaration merging
- All function parameters and return types must be explicit
- Use `zod` for runtime validation at API boundaries

## Functions

- Max 30 lines per function — if longer, extract
- One responsibility per function
- Prefer pure functions — minimize side effects
- Name functions after what they return, not what they do (`getUser` not `fetchAndParseUser`)

## Error Handling

```typescript
// ✅ Good — errors are typed and handled explicitly
const result = await getUser(id)
if (result.error) {
  return Response.json({ error: result.error }, { status: 404 })
}

// ❌ Bad — swallowing errors
try {
  const user = await getUser(id)
} catch (e) {
  console.log('failed')
}
```

- Never `console.log` in production code — use the logger utility
- Every `async` function that can fail returns `{ data, error }` pattern or throws a typed error
- API routes always return structured error objects (see stack.md)

## Tests

- Test file lives next to the file it tests: `auth.ts` → `auth.test.ts`
- Test name format: `describe('functionName') > it('should [expected behavior] when [condition]')`
- No `test.only` or `test.skip` committed to main
- Mock external services — never call real APIs in tests
- Test the behavior, not the implementation

## Git

- Branch naming: `feature/TASK-XXX-short-description`, `fix/TASK-XXX-short-description`
- Commits: follow Conventional Commits (see README)
- Never force-push to `main`
- PRs must pass CI before review

## Comments

- Don't comment *what* the code does — the code should be readable
- Comment *why* when the reason isn't obvious
- Every exported function needs a JSDoc comment

```typescript
/**
 * Validates and decodes a JWT access token.
 * Returns null if token is expired or invalid — never throws.
 */
export function verifyAccessToken(token: string): TokenPayload | null {
```
