# Security

For code that handles input, identity, money, personal data, files, URLs,
secrets, LLM output, or third-party packages. Trust follows who wrote a
value, not the channel that delivered it: a filename on a shared volume or
another process's argument is as untrusted as a form field.

## Input and output

- Validate external input at the boundary with a schema (shape, lengths,
  enums, formats) and pass only the parsed value inward.
- Parameterize every query. Never build SQL, NoSQL filters, or shell
  commands by concatenating input; pass shell arguments as an array.
- Let the framework escape output. Raw HTML (`innerHTML`,
  `dangerouslySetInnerHTML`, `v-html`) needs an allowlist sanitizer first.
- Error responses are generic; stack traces and internals go to server logs.
  Strip sensitive fields (password hashes, reset tokens) before serializing.
- Uploads: allowlist types, cap size, check content when it matters. The
  extension proves nothing.

## Access

- Check authorization on every request for the specific resource, not just
  that someone is logged in. `GET /invoices/123` must confirm the user may
  see invoice 123.
- Passwords use bcrypt, scrypt, or argon2. Session cookies are `httpOnly`,
  `secure`, and `sameSite=lax` or `strict`. Auth tokens don't go in
  `localStorage`.
- CORS lists explicit origins from config; never `*` with credentials.
- Rate limits on auth endpoints use a shared store. In-memory counters
  multiply by instance count and never fire on serverless.

## Server-side requests and paths

- A URL the user influences (webhook, import from URL, image proxy, link
  preview) can point at internal services. Allowlist scheme and host,
  resolve every DNS record and reject private, loopback, and link-local
  addresses (including `169.254.169.254` and IPv6 equivalents), and don't
  follow redirects.
- Before deleting, moving, or overwriting a path built from data: resolve
  symlinks, require the result to sit under an allowlisted root and at
  least one level below it, and stop on refusal instead of falling back to
  a broader path.

## Secrets

- Secrets come from the environment. Commit `.env.example` with
  placeholders; keep real `.env*` files and keys gitignored. Check the
  staged diff for secrets before a commit.
- A secret that reached a remote is compromised. Rotate it first, then
  clean history.
- Never log tokens, passwords, or full card numbers.

## LLM features

- Model output is untrusted input: never into `eval`, SQL, a shell, raw
  HTML, or a file path without parsing and validating it.
- Any text in the context (user message, fetched page, PDF) can carry
  instructions. The system prompt is not a security boundary; enforce
  permissions in code, scope tool access, validate tool arguments, and
  confirm destructive actions.
- Keep secrets and other tenants' data out of the context window; cap
  tokens, request rate, and recursion depth.

## Dependencies

- Adding a production dependency needs the user's go-ahead. Before
  proposing one, check maintenance, release age, download count, and the
  exact name (typosquats like `crossenv` for `cross-env`).
- Use the package manager the lockfile belongs to. Don't run forced audit
  fixes (`npm audit fix --force`); they can cross major versions. Upgrade
  one package at a time and test.
- An audit only matches known advisories. Review install scripts and
  lockfile diffs for new packages.

Sources: addyosmani/agent-skills `security-and-hardening` (MIT). Rewritten
and shortened.
