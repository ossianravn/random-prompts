# Passkeys with Better Auth

Checked against `better-auth` and `@better-auth/passkey` 1.7.7. Check the installed versions first; on a newer release, skim https://www.better-auth.com/docs/plugins/passkey for changes.

## Install

```bash
npm install @better-auth/passkey
```

Install the same version as `better-auth` (it is a peer dependency). The browser side needs `@simplewebauthn/browser`, which the plugin's client imports; add it explicitly if you call the endpoints yourself.

## Server

```ts
import { betterAuth } from "better-auth"
import { passkey } from "@better-auth/passkey"

const baseUrl = env.baseUrl // e.g. BETTER_AUTH_URL, default "http://localhost:5173"
const devOrigins = ["http://localhost:5173"] // every dev origin that runs ceremonies
const origins = env.production ? [baseUrl] : [baseUrl, ...devOrigins]

export const auth = betterAuth({
  baseURL: baseUrl,
  trustedOrigins: origins,
  plugins: [
    passkey({
      // Passkeys belong to this hostname: a new domain needs new passkeys.
      rpID: new URL(baseUrl).hostname,
      rpName: "App name", // shown in the OS prompt and password manager
      origin: origins, // exact origins, no trailing slash
    }),
  ],
})
```

Defaults worth knowing: `residentKey: "preferred"` and `userVerification: "preferred"` (discoverable passkeys, so sign-in needs no username), already-registered credentials excluded at registration, and the account email as the passkey's user name in the OS picker. `authenticatorSelection.authenticatorAttachment: "platform"` restricts enrolment to the device's own authenticator; leave it unset so password managers and phones work too.

Both verify steps call SimpleWebAuthn with `requireUserVerification: false`. To make user verification count (the step 2 decision), ask for it and enforce it; `authentication.afterVerification` runs before the session is created, so throwing there refuses the sign-in:

```ts
import { APIError } from "better-auth/api"

passkey({
  authenticatorSelection: { userVerification: "required" },
  authentication: {
    afterVerification: ({ verification }) => {
      if (!verification.authenticationInfo.userVerified)
        throw new APIError("UNAUTHORIZED", { message: "Unlock the passkey with your fingerprint, face or PIN." })
    },
  },
})
```

Other optional hooks: `registration.afterVerification` (audit, or a default name from the AAGUID via the exported `getAuthenticatorName`; Apple devices report a zero AAGUID, so keep a user-agent fallback) and `authentication.afterVerification`.

## Schema

The plugin adds a `passkey` table: `id`, `name?`, `publicKey`, `userId` (→ user, cascade delete, indexed), `credentialID` (indexed), `counter`, `deviceType`, `backedUp`, `transports?`, `createdAt?`, `aaguid?`.

- Library-managed schema: run the Better Auth CLI the installed version documents (`npx auth generate` / `npx auth migrate` on current releases; older ones used `npx @better-auth/cli generate`).
- Project-owned schema (Drizzle, Prisma): add the table by hand with those field names (the adapter maps them; keep the column naming the other auth tables use), then generate a migration with the project's own command. Read an existing auth table first and match it.

## Endpoints

Under the auth base path (often `/api/auth`):

| Endpoint | Method | Needs |
| --- | --- | --- |
| `/passkey/generate-register-options?name=…` | GET | fresh session |
| `/passkey/verify-registration` `{ response, name }` | POST | fresh session |
| `/passkey/generate-authenticate-options` | GET | nothing |
| `/passkey/verify-authentication` `{ response }` | POST | nothing; sets the session cookie |
| `/passkey/list-user-passkeys` | GET | session |
| `/passkey/update-passkey` `{ id, name }` | POST | session, owner |
| `/passkey/delete-passkey` `{ id }` | POST | session, owner |

The challenge travels in a cookie (`better-auth-passkey`), so options and verify calls must come from the same browser with credentials included.

## Client: two shapes

**With the library client** (the app already uses `createAuthClient`):

```ts
import { createAuthClient } from "better-auth/client" // or better-auth/react
import { passkeyClient } from "@better-auth/passkey/client"

export const authClient = createAuthClient({ plugins: [passkeyClient()] })

// No name here: it would become the account name in the OS picker (below).
const { data, error } = await authClient.passkey.addPasskey()
if (data) await authClient.passkey.updatePasskey({ id: data.id, name: deviceLabel() })
const result = await authClient.signIn.passkey({ autoFill: true }) // conditional UI
await authClient.passkey.listUserPasskeys()
await authClient.passkey.updatePasskey({ id, name })
await authClient.passkey.deletePasskey({ id })
```

These resolve `{ data, error }` rather than throwing (`throw: true` is ignored for the ceremony calls). For a browser-side failure `error.code` is SimpleWebAuthn's code when it recognised the failure, otherwise `AUTH_CANCELLED`, and the message is generic, so map `error.code` with the table in SKILL.md step 4.

**The label quirk.** `generate-register-options` uses its `name` query parameter as the WebAuthn user name (`userName: ctx.query?.name || user.email`), the account name password managers and the OS picker show. The plugin's own `addPasskey({ name })` sends it there too. Keep the label out of the options request: send it only in the `verify-registration` body, rename right after with `updatePasskey`, or return `{ name }` from `registration.afterVerification`.

**With the app's own fetch wrapper**: call the endpoints with `@simplewebauthn/browser` as in [../assets/passkeys-client.ts](../assets/passkeys-client.ts), which already keeps the label out of the options request. Send the ceremony response without `clientExtensionResults`, as the plugin's client does.

## Fresh sessions

Registration uses Better Auth's fresh-session middleware: the session must be younger than `session.freshAge` (seconds, default `86400`). Older sessions get `403 { code: "SESSION_NOT_FRESH", message: "Session is not fresh" }`. Apps with long sessions hit this on every enrolment after day one, and a settings page is exactly where people enrol. Handle it in the client: explain, sign the person in again (password, magic link or passkey), and bring them back to settings. Setting `freshAge: 0` disables the check for every endpoint that uses it, so treat that as a security decision.

## Recovery link without email

Better Auth's `magicLink` plugin issues the link; the app hands it to the operator instead of emailing it. See [../assets/sign-in-link.ts](../assets/sign-in-link.ts).

```ts
magicLink({
  disableSignUp: true, // links only for existing accounts (checked when the link is used)
  expiresIn: 15 * 60,
  sendMagicLink: ({ email, url }) => onSignInLink({ email, url }),
})
```

Close the web route in two layers:

1. In the API router, answer `POST <auth base>/sign-in/magic-link` with 404 before the request reaches `auth.handler` (Hono: `.post("/api/auth/sign-in/magic-link", (c) => c.json({ message: "Not found" }, 404))` above the catch-all auth route).
2. Make `createAuth` take an `onSignInLink` callback whose default throws ("Sign-in links can't be emailed yet"), so nothing leaks if the route guard is ever removed.

The operator script builds its own auth instance with a callback that captures the URL, after checking the account exists (`(await auth.$context).internalAdapter.findUserByEmail`): Better Auth issues links for any email and refuses unknown ones only when the link is used. Pass `callbackURL` (the passkey settings page) and `errorCallbackURL` (the sign-in page with an error flag, for expired or reused links) to `auth.api.signInMagicLink`. The link signs the person in; it doesn't reset a forgotten password, so the next step is adding a passkey.

**A magic link can delete the password.** When a magic link is used for an account whose `emailVerified` is false, Better Auth (1.7, `revokeUnprovenAccountAccess`) deletes every linked account, password included, ends every session, and only then marks the email verified. Accounts created by `signUpEmail` without email verification are unverified, so a recovery link silently removes the fallback the person was promised. Mark the account verified before minting the link (the operator vouches for it), as the template does, or at account creation when the app has no email verification. Test that password sign-in still works after the link is used. When the app gains email, replace both with the mailer.

## Tests

Use the framework's in-process request helper (Hono `app.request`, supertest) against an in-memory database:

```ts
it("offers registration only to a signed-in account, for this site", async () => {
  const path = "/api/auth/passkey/generate-register-options"
  expect((await app.request(path, { headers: { origin } })).status).toBe(401)

  const options = await app.request(path, { headers: { origin, cookie } })
  const body = await options.json()
  expect(body.rp).toEqual({ id: "localhost", name: "App name" })
})

it("signs in once from the operator's link", async () => {
  const url = await createSignInLink(db, " Person@Example.test ")
  const { pathname, search } = new URL(url!)
  const first = await app.request(pathname + search, { headers: { origin } })
  expect(first.headers.get("set-cookie")).toMatch(/session_token=/)
  const again = await app.request(pathname + search, { headers: { origin } })
  expect(again.headers.get("set-cookie") ?? "").not.toMatch(/session_token=[^;]+;/)
})
```

Run a full ceremony with [../assets/soft-authenticator.mjs](../assets/soft-authenticator.mjs). Keep a cookie jar: the options call sets the `better-auth-passkey` challenge cookie, and a helper that keeps only the first `Set-Cookie` loses it.

```ts
const device = softAuthenticator({ origin })
const options = await (await call("/api/auth/passkey/generate-register-options")).json()
expect(options.user.name).toBe("person@example.test") // the email, not a label
const { clientExtensionResults, ...registration } = device.create(options)
const registered = await call("/api/auth/passkey/verify-registration", { response: registration, name: "Test key" })
expect(registered.status).toBe(200)

jar.clear() // signed out
const authOptions = await (await call("/api/auth/passkey/generate-authenticate-options")).json()
const { clientExtensionResults: _, ...assertion } = device.get(authOptions)
expect((await call("/api/auth/passkey/verify-authentication", { response: assertion })).status).toBe(200)
// the jar now holds a session cookie; device.get(options, { from: "https://evil.example" }) must fail
```

Also cover: no link for an unknown email, and `POST /api/auth/sign-in/magic-link` failing over the web. The browser side (prompts, autofill) needs [verification.md](verification.md).
