// Template: recovery without email, for Better Auth. An operator runs a
// command (sign-in-link-command.ts) that prints a link signing an existing
// account in once, within 15 minutes. This module makes the link.
//
// Requires the magicLink plugin in createAuth, with an injectable callback:
//
//   export function createAuth(db, { onSignInLink = () => {
//     throw new Error("Sign-in links can't be emailed yet. Use the sign-in-link command.")
//   } } = {}) {
//     return betterAuth({
//       …,
//       plugins: [
//         passkey({ … }),
//         magicLink({
//           disableSignUp: true,
//           expiresIn: 15 * 60,
//           sendMagicLink: ({ email, url }) => onSignInLink({ email, url }),
//         }),
//       ],
//     })
//   }
//
// and the web route closed while the app can't email (Hono example):
//   .post("/api/auth/sign-in/magic-link", (c) => c.json({ message: "Not found" }, 404))
//
// Tests call createSignInLink directly. Adapt the imports and the database
// type to the project.
import { createAuth } from "./auth.ts"
import type { Db } from "./db/client.ts"

/**
 * A single-use sign-in link for an existing account; undefined for an unknown
 * email. `landing` is where the link signs the person in to: the page where
 * they add a new passkey.
 */
export async function createSignInLink(
  db: Db,
  email: string,
  { landing = "/settings", expired = "/sign-in?error=link" } = {},
) {
  const address = email.trim().toLowerCase()
  let url: string | undefined
  const auth = createAuth(db, { onSignInLink: (link) => void (url = link.url) })
  const context = await auth.$context

  // Better Auth sends links for unknown emails too (no account enumeration over
  // the web); an operator command can say plainly that there is no account.
  const found = await context.internalAdapter.findUserByEmail(address)

  if (!found) return undefined

  // Using a magic link on an account whose email isn't verified deletes its
  // password and other sign-in methods, and ends its sessions (Better Auth's
  // revokeUnprovenAccountAccess). The operator vouches for this account, so
  // mark it verified first and the password survives recovery.
  if (!found.user.emailVerified)
    await context.internalAdapter.updateUser(found.user.id, { emailVerified: true })

  await auth.api.signInMagicLink({
    body: { email: address, callbackURL: landing, errorCallbackURL: expired },
    headers: new Headers(),
  })

  return url
}

