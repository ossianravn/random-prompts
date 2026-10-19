# Cleaning up after a Codex run

Order matters: a worktree can hold links into the main checkout's dependency folder, and removing the worktree
first can follow those links and delete the real dependencies.

1. **Remove links first.** Delete every symbolic link or junction inside the worktree (build tools add their own, for
   example under `.next/**/node_modules`), deepest first, then confirm none remain.
   - Windows PowerShell:
     `Get-ChildItem <worktree> -Recurse -Force -Attributes ReparsePoint | Sort-Object { $_.FullName.Length } -Descending | ForEach-Object { $_.Delete() }`
   - macOS/Linux: `find <worktree> -type l -delete`
2. **Check the main dependencies survived**, e.g. count files in a few large packages before and after.
3. **Stop the plugin's leftovers.** The Codex plugin can leave an `app-server-broker.mjs` process (and children) per
   worktree whose `--cwd` is that worktree; it keeps the folder locked. Stop only processes whose command line names
   that worktree.
   - Windows: `Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match [regex]::Escape('<worktree name>') }`
     then `Stop-Process -Id <id> -Force` for each.
4. **Remove the worktree and its branch:** `git worktree unlock <path>` (if locked), `git worktree remove --force <path>`,
   `git branch -D <branch>` — after its commit is cherry-picked or merged.
5. **Leftovers that cannot be deleted**: when the app ran inside Codex's Windows sandbox, folders it created with
   private permissions belong to the sandbox account; deleting them needs an administrator prompt. Tell the user the
   paths instead of escalating, and keep app state out of worktrees in future briefs.
