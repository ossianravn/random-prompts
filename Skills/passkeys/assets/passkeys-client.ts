// Template: passkeys in the browser, calling Better Auth's passkey endpoints
// with @simplewebauthn/browser. Adapt APP_NAME, AUTH_BASE and `call` to the
// app (reuse its fetch wrapper if it has one). The browser runs the WebAuthn
// ceremony; the server keeps the public keys. Every failure becomes a
// PasskeyError whose `reason` tells the UI what to do.
import {
  browserSupportsWebAuthn,
  browserSupportsWebAuthnAutofill,
  startAuthentication,
  startRegistration,
  WebAuthnError,
  type PublicKeyCredentialCreationOptionsJSON,
  type PublicKeyCredentialRequestOptionsJSON,
} from "@simplewebauthn/browser"

const APP_NAME = "App"
const AUTH_BASE = "/api/auth"

export interface PasskeyRecord {
  id: string
  name?: string | null
  /** "multiDevice" passkeys sync, e.g. through iCloud Keychain or Google Password Manager. */
  deviceType: string
  /** Shown as "Synced" when true, "This device only" when false. */
  backedUp: boolean
  createdAt?: string | null
}

/**
 * - cancelled: the prompt was closed, or (at sign-in) the device had no
 *   passkey: browsers report both the same way. Registration shows nothing;
 *   sign-in shows the message as a quiet hint.
 * - reauth: the session is too old to add a passkey; sign in again, then retry.
 * - signed-out: the session ended; send them to sign in.
 * - failed: show the message.
 */
export type PasskeyFailure = "cancelled" | "reauth" | "signed-out" | "failed"

export class PasskeyError extends Error {
  constructor(
    message: string,
    readonly reason: PasskeyFailure = "failed",
  ) {
    super(message)
  }
}

/** `session`: the request needs a signed-in session, so a 401 means signed out. */
async function call<T>(
  path: string,
  body?: unknown,
  { session = true } = {},
): Promise<T> {
  const response = await fetch(AUTH_BASE + path, {
    method: body === undefined ? "GET" : "POST",
    credentials: "include",
    headers: body === undefined ? undefined : { "content-type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
  })
  const data = await response.json().catch(() => null)

  if (response.ok) return data as T

  if (response.status === 401 && session)
    throw new PasskeyError("You've been signed out. Sign in again to continue.", "signed-out")

  if (data?.code === "SESSION_NOT_FRESH")
    throw new PasskeyError("To add a passkey, sign in again first.", "reauth")

  throw new PasskeyError(data?.message ?? "Something went wrong. Try again.")
}

export const passkeysSupported = () => browserSupportsWebAuthn()

export const passkeyAutofillSupported = () => browserSupportsWebAuthnAutofill()

/** The ceremony response as the server expects it, without extension results. */
function credentialOf<R extends { clientExtensionResults: unknown }>(response: R) {
  const credential: Partial<R> = { ...response }

  delete credential.clientExtensionResults

  return credential
}

function ceremonyError(
  error: unknown,
  fallback: string,
  cancelled = "The passkey prompt was closed.",
): PasskeyError {
  const code = error instanceof WebAuthnError ? error.code : ""
  const name = error instanceof Error ? error.name : ""

  if (code === "ERROR_AUTHENTICATOR_PREVIOUSLY_REGISTERED")
    return new PasskeyError(`This device already has a passkey for ${APP_NAME}.`)

  // Browsers refuse WebAuthn on IP addresses, e.g. 127.0.0.1 in development.
  if (code === "ERROR_INVALID_DOMAIN")
    return new PasskeyError(
      `Passkeys don't work on an IP address. Open localhost${location.port ? `:${location.port}` : ""} instead.`,
    )

  if (code === "ERROR_CEREMONY_ABORTED" || name === "NotAllowedError" || name === "AbortError")
    return new PasskeyError(cancelled, "cancelled")

  // The browser's own reason, for whoever debugs it; the person gets the way on.
  console.warn("Passkey ceremony failed:", error)

  return new PasskeyError(fallback)
}

/**
 * Creates a passkey for the signed-in account on this device. The label goes
 * only to the verify step: Better Auth uses a `name` on the options request
 * as the account name the OS picker shows, which should stay the email.
 */
export async function addPasskey(name = deviceLabel()) {
  const options = await call<PublicKeyCredentialCreationOptionsJSON>(
    "/passkey/generate-register-options",
  )
  let response: Awaited<ReturnType<typeof startRegistration>>

  try {
    response = await startRegistration({ optionsJSON: options })
  } catch (error) {
    throw ceremonyError(error, "The passkey wasn't created. Try again, or try another device.")
  }

  return call<PasskeyRecord>("/passkey/verify-registration", { response: credentialOf(response), name })
}

const noPasskey =
  "No passkey worked. If you haven't added one on this device, sign in another way, then add it in settings."

/**
 * Signs in with a passkey. With `autofill`, the browser offers passkeys in the
 * username field's suggestions (needs autocomplete="username webauthn")
 * instead of opening a prompt; starting another ceremony cancels it.
 */
export async function signInWithPasskey({ autofill = false } = {}) {
  const options = await call<PublicKeyCredentialRequestOptionsJSON>(
    "/passkey/generate-authenticate-options",
    undefined,
    { session: false },
  )
  let response: Awaited<ReturnType<typeof startAuthentication>>

  try {
    response = await startAuthentication({ optionsJSON: options, useBrowserAutofill: autofill })
  } catch (error) {
    throw ceremonyError(
      error,
      noPasskey,
      "No passkey on this device? Sign in another way, then add one in settings.",
    )
  }

  // A 401 here means the server doesn't know this passkey, e.g. one a
  // password manager offered from another app on localhost.
  await call(
    "/passkey/verify-authentication",
    { response: credentialOf(response) },
    { session: false },
  ).catch((error: unknown) => {
    throw error instanceof PasskeyError && error.reason === "failed" ? error : new PasskeyError(noPasskey)
  })
}

export const listPasskeys = () => call<PasskeyRecord[]>("/passkey/list-user-passkeys")

export const renamePasskey = (id: string, name: string) => call("/passkey/update-passkey", { id, name })

export const deletePasskey = (id: string) => call("/passkey/delete-passkey", { id })

/** A default name for a new passkey, such as "Chrome on Windows". */
export function deviceLabel(userAgent = navigator.userAgent) {
  const platforms: [RegExp, string][] = [
    [/iPhone/u, "iPhone"],
    [/iPad/u, "iPad"],
    [/Android/u, "Android"],
    [/Mac OS X/u, "Mac"],
    [/Windows/u, "Windows"],
    [/Linux/u, "Linux"],
  ]
  // Order matters: Edge's user agent also names Chrome, Chrome's names Safari.
  const browsers: [RegExp, string][] = [
    [/Edg\//u, "Edge"],
    [/Firefox\//u, "Firefox"],
    [/Chrome\//u, "Chrome"],
    [/Safari\//u, "Safari"],
  ]
  const platform = platforms.find(([pattern]) => pattern.test(userAgent))?.[1] ?? "this device"
  const browser = browsers.find(([pattern]) => pattern.test(userAgent))?.[1]

  return browser ? `${browser} on ${platform}` : platform
}
