// A software passkey for server tests. It answers registration and sign-in
// options with the same JSON @simplewebauthn/browser's startRegistration and
// startAuthentication return, signed with a real P-256 key, so the server's
// verification runs end to end without a browser. Attestation "none".
//
//   const device = softAuthenticator({ origin: "http://localhost:5173" })
//   const registration = device.create(registrationOptionsJSON)
//   const assertion = device.get(authenticationOptionsJSON)
//   device.get(options, { from: "https://evil.example" }) // wrong-origin test
//
// Checked against @simplewebauthn/server 13 and Better Auth's passkey plugin 1.7.
import { createHash, generateKeyPairSync, randomBytes, sign } from "node:crypto"

const b64url = (bytes) => Buffer.from(bytes).toString("base64url")
const sha256 = (data) => createHash("sha256").update(data).digest()

const USER_PRESENT = 0x01
const USER_VERIFIED = 0x04
const BACKUP_ELIGIBLE = 0x08
const BACKED_UP = 0x10
const ATTESTED_DATA = 0x40

/** Just enough CBOR for WebAuthn: integers, text, bytes and maps. */
function cbor(value) {
  const head = (major, length) => {
    if (length < 24) return Buffer.from([(major << 5) | length])
    if (length < 256) return Buffer.from([(major << 5) | 24, length])
    const out = Buffer.alloc(3)
    out[0] = (major << 5) | 25
    out.writeUInt16BE(length, 1)
    return out
  }
  if (typeof value === "number")
    return value >= 0 ? head(0, value) : head(1, -1 - value)
  if (typeof value === "string")
    return Buffer.concat([head(3, Buffer.byteLength(value)), Buffer.from(value)])
  if (value instanceof Uint8Array)
    return Buffer.concat([head(2, value.length), value])
  if (value instanceof Map)
    return Buffer.concat([
      head(5, value.size),
      ...[...value].flatMap(([key, item]) => [cbor(key), cbor(item)]),
    ])
  throw new Error(`Can't encode ${value}`)
}

/**
 * @param {{ origin: string, backedUp?: boolean, userVerified?: boolean }} options
 * backedUp: report a synced passkey; userVerified: false to test servers that
 * require user verification.
 */
export function softAuthenticator({ origin, backedUp = false, userVerified = true }) {
  const { privateKey, publicKey } = generateKeyPairSync("ec", { namedCurve: "P-256" })
  const { x, y } = publicKey.export({ format: "jwk" })
  const rawId = randomBytes(16)
  const id = b64url(rawId)
  const flags =
    USER_PRESENT |
    (userVerified ? USER_VERIFIED : 0) |
    (backedUp ? BACKUP_ELIGIBLE | BACKED_UP : 0)
  let signCount = 0
  let userHandle

  const clientData = (type, challenge, from) =>
    Buffer.from(JSON.stringify({ type, challenge, origin: from, crossOrigin: false }))

  return {
    id,

    /** Like startRegistration({ optionsJSON }). */
    create(options, { from = origin } = {}) {
      userHandle = b64url(Buffer.from(options.user.id, "base64url")) // as a browser re-encodes it
      const coseKey = cbor(
        new Map([
          [1, 2], // kty: EC2
          [3, -7], // alg: ES256
          [-1, 1], // crv: P-256
          [-2, Buffer.from(x, "base64url")],
          [-3, Buffer.from(y, "base64url")],
        ]),
      )
      const idLength = Buffer.alloc(2)
      idLength.writeUInt16BE(rawId.length)
      const authData = Buffer.concat([
        sha256(options.rp.id),
        Buffer.from([flags | ATTESTED_DATA]),
        Buffer.alloc(4), // sign count 0
        Buffer.alloc(16), // AAGUID: zeros, as most platforms report
        idLength,
        rawId,
        coseKey,
      ])
      const attestationObject = cbor(
        new Map([
          ["fmt", "none"],
          ["attStmt", new Map()],
          ["authData", authData],
        ]),
      )

      return {
        id,
        rawId: id,
        type: "public-key",
        response: {
          clientDataJSON: b64url(clientData("webauthn.create", options.challenge, from)),
          attestationObject: b64url(attestationObject),
          transports: ["internal"],
        },
        clientExtensionResults: {},
        authenticatorAttachment: "platform",
      }
    },

    /** Like startAuthentication({ optionsJSON }). */
    get(options, { from = origin } = {}) {
      signCount += 1
      const count = Buffer.alloc(4)
      count.writeUInt32BE(signCount)
      const authenticatorData = Buffer.concat([sha256(options.rpId), Buffer.from([flags]), count])
      const clientDataJSON = clientData("webauthn.get", options.challenge, from)
      const signature = sign(
        "sha256",
        Buffer.concat([authenticatorData, sha256(clientDataJSON)]),
        privateKey,
      )

      return {
        id,
        rawId: id,
        type: "public-key",
        response: {
          clientDataJSON: b64url(clientDataJSON),
          authenticatorData: b64url(authenticatorData),
          signature: b64url(signature),
          userHandle,
        },
        clientExtensionResults: {},
        authenticatorAttachment: "platform",
      }
    },
  }
}
