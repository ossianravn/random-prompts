// Template: the operator's recovery command, e.g. server/tools/sign-in-link.ts.
//   npm run sign-in-link -- person@example.com
//   node server/tools/sign-in-link.ts person@example.com   (container terminal)
// Prints a link that signs that account in once, within 15 minutes. Use it
// when no passkey or other sign-in works; then add a new passkey.
import { openDatabase } from "../db/client.ts"
import { env } from "../env.ts"
import { createSignInLink } from "../sign-in-link.ts"

const email = process.argv[2]

if (!email) {
  console.error("Usage: node server/tools/sign-in-link.ts <email>")
  process.exit(1)
}

const url = await createSignInLink(openDatabase(env.databasePath), email)

if (!url) {
  console.error(`No account uses ${email}.`)
  process.exit(1)
}

console.log(`Open this link within 15 minutes to sign in (it works once):\n\n${url}\n`)
