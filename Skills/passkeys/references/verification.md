# Verifying passkeys in a browser

A real ceremony stops at an OS prompt that only a person can answer. Chromium's **virtual authenticator** (DevTools protocol, `WebAuthn` domain) answers it instead, so an agent can run registration and sign-in end to end. The credentials live only in that browser context.

Use the project's Playwright if it has one; otherwise a one-off script in a temp directory (`npm i playwright`, `npx playwright install chromium`). Run it against the dev server on `localhost`.

```ts
import { chromium } from "playwright"

const base = "http://localhost:5173"
const browser = await chromium.launch()
const page = await browser.newPage()
const cdp = await page.context().newCDPSession(page)

await cdp.send("WebAuthn.enable")
const { authenticatorId } = await cdp.send("WebAuthn.addVirtualAuthenticator", {
  options: {
    protocol: "ctap2",
    transport: "internal", // behaves like Windows Hello / Touch ID
    hasResidentKey: true, // discoverable passkeys
    hasUserVerification: true,
    isUserVerified: true,
    automaticPresenceSimulation: true, // answers the prompt
  },
})

// 1. Sign in with the fallback (seed or test account), open settings.
await page.goto(`${base}/sign-in`)
// … fill the form the app actually has …
await page.goto(`${base}/settings`)
await page.getByRole("button", { name: "Add a passkey" }).click()
await page.getByText("This device only").or(page.getByText("Synced")).waitFor()

const { credentials } = await cdp.send("WebAuthn.getCredentials", { authenticatorId })
console.log("credentials:", credentials.length) // expect 1

// 2. Sign out, then sign in with the passkey alone.
// … click the app's sign-out control …
await page.goto(`${base}/sign-in`)
await page.getByRole("button", { name: "Sign in with a passkey" }).click()
await page.waitForURL((url) => !url.pathname.includes("sign-in"))

await browser.close()
```

Adapt selectors to the app's real labels. Worth running too:

- **Second enrolment on the same authenticator** shows the "already has a passkey" message (`excludeCredentials`).
- **Cancelled prompt**: set `isUserVerified: false` and `automaticPresenceSimulation: false`, click the button, and check the UI returns to idle without an error after the timeout, or call `WebAuthn.removeVirtualAuthenticator` mid-ceremony.
- **IP address**: open `http://127.0.0.1:<port>/sign-in`, click the passkey button, and check the "open localhost" message.

Conditional UI (passkeys in the email field's suggestions) depends on the browser's autofill surface; confirm it by hand.

## Hand-off to the person

Tell the user, in steps, how to try it on their own machine: the exact localhost URL, how to sign in (seed account or recovery command), where "Add a passkey" is, to pick this device (Windows Hello, Touch ID or their password manager) when asked where to save it, then sign out and use "Sign in with a passkey". Remind them a passkey made on localhost won't work on the deployed domain.
