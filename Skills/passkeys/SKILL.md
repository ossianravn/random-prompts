---
name: passkeys
description: Passkey (WebAuthn) sign-in for a web app, set up end to end - server plugin, sign-in and enrolment UI, recovery when no passkey works, local development and verification. Better Auth first (@better-auth/passkey); SimpleWebAuthn when the app uses another auth library. Use when adding passkeys to a project, or when existing passkey sign-in fails ("no passkeys" on the phone, "Unauthorized" or "Session is not fresh" when adding one, nothing happens on 127.0.0.1).
---

# Passkeys

A passkey is a key pair held by the person's device or password manager. The server keeps the public key; the browser runs the WebAuthn **ceremony** (registration or authentication) and the OS shows its own prompt (Windows Hello, Touch ID, a phone via QR, a security key). Three words carry this skill:

- **RP ID**: the domain a passkey belongs to. A passkey made for one RP ID never works on another, so this choice outlives every other.
- **Fallback**: another everyday way to sign in (password, emailed magic link).
- **Recovery**: getting back in when no passkey and no fallback works.

## 1. Survey the app

Read the code until you can state each of these:

- The auth library and its version, and how the browser talks to it: the library's client (`createAuthClient`) or the app's own fetch wrapper. Whether the frontend has a bundler.
- Every origin the app is served from: dev URL and port, preview/staging, production, custom domains. Find the base-URL setting (e.g. `BETTER_AUTH_URL`), its default, `.env.example`, and the URL the dev server prints on start: people open the printed URL.
- The database and its migration workflow (CLI-generated schema, Drizzle/Prisma schema the project owns, raw SQL).
- The existing sign-in methods, whether the app can send email, any existing password reset, and how sign-up works (open, invite-only, first-run setup).
- How sign-out is triggered (a button calling an endpoint, or a route/link whose loader signs out) and whether the router preloads links on hover.
- Session lifetime and, for Better Auth, `session.freshAge` (default one day).

## 2. Settle the product decisions

These belong to the user. Present each with your recommendation and the reason, then record the answers wherever the project records decisions (product doc, ADR, README).

| Decision | Recommend | Why |
| --- | --- | --- |
| Keep a fallback? | Keep the existing password or magic link | A person whose only device is lost is locked out without one |
| Recovery path | Reuse what exists (password reset, emailed magic link). Add an operator command that prints a one-time sign-in link only when nothing exists and the operator can vouch for the person (single-user or self-hosted apps), or passkeys are the only sign-in | Recovery has to work when every passkey is gone, without adding an attack surface the app doesn't need |
| When to offer enrolment | Right after sign-up or first sign-in (skippable), after a password sign-in while the account has none, and in account settings | People add a passkey at the moment they just proved who they are |
| Removing the last passkey | Allowed when a fallback exists; blocked otherwise | Never let someone remove their only way in |
| User verification | Better Auth's default ("preferred", not enforced); require it (`userVerification: "required"` plus server enforcement) when the passkey is the only factor and security keys without a PIN must not count | Platform passkeys always verify; the choice only matters for PIN-less security keys |
| RP ID | The production hostname; a parent domain (`example.com` for `app.example.com`) only if subdomains must share passkeys | Changing it later orphans every enrolled passkey |
| Passkey-first sign-up (no password at all) | Only when asked for | Needs registration without a session (Better Auth `registration.requireSession: false` + `resolveUser`) and a recovery path from day one |

## 3. Configure the server

Branch on the auth library:

- **Better Auth** → follow [references/better-auth.md](references/better-auth.md).
- **A hosted provider with built-in passkeys** → enable it there and keep only steps 5–7 of this skill; check its current docs.
- **Anything else** → [references/simplewebauthn.md](references/simplewebauthn.md).

Rules for every branch:

- Derive the RP ID from the configured base URL (`new URL(baseUrl).hostname`: no scheme, no port) rather than hard-coding it, so each environment gets its own.
- List exact origins, scheme and port included (`http://localhost:5173`), for every environment that runs ceremonies. Better Auth also needs them in `trustedOrigins`.
- Browsers refuse WebAuthn on IP addresses, so `127.0.0.1` fails before any prompt appears. Make every dev default, example env file, doc and printed URL say `http://localhost:<port>`. Existing local `.env` files keep the old value, so have the server warn at start when the configured base URL's hostname is an IP.
- Registration requires a signed-in session (Better Auth: a **fresh** one). Authentication requires nothing, and identifies the person only from the stored passkey.

## 4. Write one client module

Put every ceremony in one module (`lib/passkeys.ts` or beside the auth client): support checks, add, sign in (button and autofill), list, rename, remove, and a default device label. [assets/passkeys-client.ts](assets/passkeys-client.ts) is a working template for calling Better Auth's endpoints directly; with `passkeyClient()` keep its error mapping and let the plugin make the calls. Send the passkey's label only with the verify step: Better Auth uses a `name` on the registration-options request as the account name the OS picker shows, which should stay the email.

Map ceremony failures to messages that say what to do next. The module is done when each row below has its message:

| Failure | Signal | Message |
| --- | --- | --- |
| Registration prompt closed or timed out | `NotAllowedError`, `AbortError`, `ERROR_CEREMONY_ABORTED` | None. Restore the button: the person chose this |
| Sign-in prompt closed, or no passkey on this device | the same signals: browsers report both alike, for privacy | A quiet hint, not an error: "No passkey on this device? Sign in another way, then add one in settings." |
| Page on an IP address | `ERROR_INVALID_DOMAIN` | "Passkeys don't work on an IP address. Open localhost:PORT instead." |
| Device already enrolled | `ERROR_AUTHENTICATOR_PREVIOUSLY_REGISTERED` | "This device already has a passkey for APP." |
| Session too old to enrol (Better Auth) | 403 `SESSION_NOT_FRESH` | "To add a passkey, sign in again first." Then send them through sign-in and back |
| Signed out meanwhile | 401 on a request that needs a session | "You've been signed out. Sign in again to continue." |
| Server doesn't know the passkey, or any other sign-in failure | 401 on sign-in verify, other errors | "No passkey worked. If you haven't added one on this device, sign in another way, then add it in settings." |

Log the raw error (`console.warn`) for whoever debugs it; show the person the way on.

## 5. Build the UI

- **Sign-in**: a "Sign in with a passkey" button above the fallback form, shown only when `browserSupportsWebAuthn()`. Add **conditional UI**: give the username/email input `autocomplete="username webauthn"` (`webauthn` last) and start one autofill request when `browserSupportsWebAuthnAutofill()` resolves true. Only one ceremony runs at a time and each new one aborts the last: skip the autofill request while a button ceremony is in flight, swallow the autofill rejection the button causes, and restart autofill after a button ceremony fails or is cancelled.
- **Enrolment step**: at the moments chosen in step 2, "Add a passkey" with "Skip for now". One sentence on what it is ("Sign in with your fingerprint, face, device PIN or password manager"). Name the passkey after the device ("Chrome on Windows").
- **Settings**: list each passkey with its name, "Synced" or "This device only" (from `backedUp`) and the date added; rename; remove with an inline confirmation; "Add a passkey". When the browser lacks support, say so instead of showing a dead button. After a removal, where `PublicKeyCredential.signalUnknownCredential` exists, call it with the RP ID and credential ID so the password manager stops offering the passkey.
- Copy speaks to people: "passkey", "this device", "sign in". Keep "WebAuthn", "credential" and "RP ID" in code and docs.

## 6. Build the recovery path

Implement the decision from step 2. For an operator command: a script that, given an email, creates a single-use sign-in link valid for minutes and prints it, refusing unknown emails. Land the link where the next step happens (passkey settings) and send expired or reused links to the sign-in page with a message. Keep link requests unreachable over the web while the app can't email: anyone could request a link otherwise. [assets/sign-in-link.ts](assets/sign-in-link.ts) and [assets/sign-in-link-command.ts](assets/sign-in-link-command.ts) are the Better Auth version. Document the exact command for local and deployed environments (e.g. the container terminal), and tell the operator to open the link directly in a browser: chat apps' link previews can use up a single-use link.

## 7. Verify

Done means each of these ran:

- **Server tests**, with [assets/soft-authenticator.mjs](assets/soft-authenticator.mjs) answering the ceremonies (a software passkey proven against SimpleWebAuthn 13 and Better Auth 1.7): registration needs a session and names the right RP ID and account; register then sign in with the passkey alone; a replayed response, a wrong origin and an unknown credential are refused alike; list, rename and remove reach only the owner's passkeys; the recovery link signs in exactly once, leaves the password working, an unknown email gets none, and the web cannot request one. Carry every `Set-Cookie` between requests: the options call sets a challenge cookie. Better Auth examples are in its reference.
- **Browser run**: drive a real registration and sign-in with a virtual authenticator, which needs no human at an OS prompt. See [references/verification.md](references/verification.md).
- **Static checks** the project defines (typecheck, lint, tests).
- **Hand-off**: tell the user how to try it themselves: open the localhost URL, add a passkey in settings, choose this device when the OS asks where to save it, sign out, sign in with it.

## Field notes

What went wrong on real projects, and what each symptom means:

- **Phone QR says "no passkeys"**: the phone offers only passkeys stored on that phone for this RP ID. Usually none exists anywhere yet; one must be created while signed in. On Windows the QR option appears when Windows Hello has no passkey for the site or isn't set up (it needs a PIN under Settings → Accounts → Sign-in options).
- **Passkeys from other projects show up on localhost**: every local app shares the RP ID `localhost`, so password managers offer passkeys from other local projects; choosing one fails with a 401 at verify.
- **Works locally, not in production (or the reverse)**: by design. Each RP ID needs its own passkeys; tell the user to add one in each place.
- **People keep landing on 127.0.0.1**: the dev server prints it (e.g. Vite started with `--host 127.0.0.1`), or an old `.env` holds it. Fix what's printed and the defaults, and warn at start.
- **"Unauthorized" when adding a passkey**: the session ended without the person noticing. One real cause: sign-out lived in a route the router preloads on hover or focus (TanStack Router `defaultPreload: "intent"`, Next.js `<Link>` prefetch, Remix `prefetch="intent"`), so passing over "Sign out" signed the person out. Make sign-out a button that calls the endpoint, or skip the side effect on preload (TanStack Router: `beforeLoad: ({ preload }) => { if (preload) return; … }`).
- **"Session is not fresh" when adding a passkey (Better Auth)**: registration requires a session younger than `session.freshAge` (default 24 h). With long sessions this hits everyone after the first day. Handle the 403 as a re-authentication step; lowering `freshAge` to 0 also removes the check from Better Auth's other sensitive endpoints, so choose that only deliberately. If re-authentication accepts a passkey, check it belongs to the signed-in account.
- **The password stopped working after a recovery link (Better Auth)**: a magic link used on an account whose email isn't verified deletes its password and sessions. Mark the account verified before minting the link; see the Better Auth reference.
- **Passkey listed as "Chrome on Windows" instead of the email in the password manager**: the label was sent as `name` on the registration-options request (see step 4).
- **Better Auth's client returns errors instead of throwing**: `signIn.passkey` and `addPasskey` resolve `{ data, error }`; `error.code` is SimpleWebAuthn's code when it recognised the failure, otherwise `AUTH_CANCELLED`, and the message is generic.
