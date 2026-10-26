# Passkeys on other auth stacks

For apps whose auth library has no passkey support. First look for it: several libraries and hosted providers ship passkeys (a plugin, a provider, or a dashboard switch), and the library's own implementation keeps sessions, accounts and passkeys consistent. Hand-roll only when none exists, with SimpleWebAuthn (`@simplewebauthn/server` and `@simplewebauthn/browser`, checked against 13.x) and the app's existing session mechanism.

## Store

One row per passkey, linked to the user:

| Field | From | Use |
| --- | --- | --- |
| `credentialId` (unique) | `registrationInfo.credential.id` | Look up the passkey at sign-in |
| `publicKey` (bytes, or base64url text) | `registrationInfo.credential.publicKey` | Verify signatures |
| `counter` | `registrationInfo.credential.counter` | Update after every sign-in |
| `transports` | `registrationInfo.credential.transports` | Hints for later ceremonies |
| `deviceType`, `backedUp` | `credentialDeviceType`, `credentialBackedUp` | "Synced" vs "This device only" |
| `name`, `createdAt` | the client, now | Settings list |
| `userId` | the session | Owner |

Give each user a stable random WebAuthn user ID (bytes), separate from the database ID and email, and keep it on the user row: it is what the passkey stores as its user handle.

## Challenges

Every ceremony starts with a server-made challenge. Store it server-side, expire it within minutes, and delete it on first use, whether verification succeeds or fails. Reusing a challenge would let a captured response be replayed.

Where it lives matters, because conditional UI fetches sign-in options on every visit to the sign-in page. Keeping it in the app's login session creates an anonymous session per visit, with the login session's lifetime, in a store that may be memory. Prefer a short-lived row keyed by an HTTP-only cookie that expires with the challenge (Better Auth's approach); if it must sit in the session, give pre-sign-in sessions a short lifetime. Either way, regenerate the session id on every sign-in and sign-up (express-session: `req.session.regenerate`), so a pre-sign-in id never carries over.

## Registration (signed in)

```ts
import { generateRegistrationOptions, verifyRegistrationResponse } from "@simplewebauthn/server"

const options = await generateRegistrationOptions({
  rpName: "App name",
  rpID, // new URL(baseUrl).hostname
  userName: user.email,
  userID: user.webauthnUserId, // Uint8Array
  attestationType: "none",
  excludeCredentials: existing.map((p) => ({ id: p.credentialId, transports: p.transports })),
  authenticatorSelection: { residentKey: "preferred", userVerification }, // see below
})
// save options.challenge for this session, return options

const { verified, registrationInfo } = await verifyRegistrationResponse({
  response, // from startRegistration on the client
  expectedChallenge,
  expectedOrigin: origins, // exact origins, array allowed
  expectedRPID: rpID,
  requireUserVerification: userVerification === "required",
})
```

`userVerification` is the step 2 decision: `"preferred"` with `requireUserVerification: false` (Better Auth's behaviour) accepts PIN-less security keys as the only factor; `"required"` with `requireUserVerification: true` insists on a fingerprint, face or PIN. Use the same value in both ceremonies.

Require a recent sign-in before registering if the app has a notion of re-authentication for sensitive changes.

## Authentication (signed out)

```ts
import { generateAuthenticationOptions, verifyAuthenticationResponse } from "@simplewebauthn/server"

const options = await generateAuthenticationOptions({ rpID, userVerification })
// no allowCredentials: discoverable passkeys let the person pick an account

const passkey = await findByCredentialId(response.id)
const { verified, authenticationInfo } = await verifyAuthenticationResponse({
  response,
  expectedChallenge,
  expectedOrigin: origins,
  expectedRPID: rpID,
  credential: { id: passkey.credentialId, publicKey: passkey.publicKey, counter: passkey.counter, transports: passkey.transports },
  requireUserVerification: userVerification === "required",
})
// on success: update counter to authenticationInfo.newCounter, then create the session
// the same way the app's password sign-in does
```

Identify the person only from the stored passkey row (`passkey.userId`), never from an email or id the browser sends, and check `response.response.userHandle`, when present, matches that user's WebAuthn user ID. Create the session through the app's own auth library so cookies, expiry and sign-out behave as for every other method. An unknown credential ID gets the same generic failure as a bad signature.

## Tests

Drive both ceremonies with [../assets/soft-authenticator.mjs](../assets/soft-authenticator.mjs): it signs real responses, so `verifyRegistrationResponse` and `verifyAuthenticationResponse` run for real. Cover register then sign in, a replayed response (challenge already spent), `{ from: "https://evil.example" }`, an unknown credential, `userVerified: false` when verification is required, and owner scoping on list, rename and remove.

## Browser

Without a bundler, serve the library's prebuilt file, `node_modules/@simplewebauthn/browser/dist/bundle/index.umd.min.js` (its `unpkg` entry; it defines the global `SimpleWebAuthnBrowser`), from a static route.

Same as the Better Auth template ([../assets/passkeys-client.ts](../assets/passkeys-client.ts)): `startRegistration({ optionsJSON })`, `startAuthentication({ optionsJSON, useBrowserAutofill })`, and the error mapping in SKILL.md step 4. Point its requests at your own endpoints.
