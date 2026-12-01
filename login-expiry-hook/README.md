# login-expiry-hook — warns before your Claude Code login expires

Claude Code logins expire after about 30 days, and an expired login also stops Remote Control. This hook warns 3 days before expiry, at session start and on every prompt. Otherwise it prints nothing.

- Reads `~/.claude/.credentials.json` (Linux) or the Keychain item `Claude Code-credentials` (macOS)
- Needs only `python3`

## Quick start
1. Copy the script and make it executable:
   ```bash
   mkdir -p ~/.claude/hooks
   cp login_expiry_check.py ~/.claude/hooks/
   chmod +x ~/.claude/hooks/login_expiry_check.py
   ```
2. Merge the `hooks` block from `settings-hooks.json` into `~/.claude/settings.json`. Keep any hooks you already have.
3. Restart Claude Code.

## Verify
- `echo '{}' | python3 ~/.claude/hooks/login_expiry_check.py` prints nothing (login is more than 3 days from expiry).
- `echo '{}' | LOGIN_WARN_DAYS=60 python3 ~/.claude/hooks/login_expiry_check.py` prints a JSON warning with the expiry date.

## Common issues
| Symptom | Fix |
|---|---|
| macOS asks to allow `security` to access "Claude Code-credentials" | Click **Always Allow**. It is a one-time prompt. |
| Test with `LOGIN_WARN_DAYS=60` prints nothing | The login couldn't be read. Run `/login` in Claude Code, then test again. |
| Warning shows up | Run `/login` at the computer. It can't be renewed remotely. |
