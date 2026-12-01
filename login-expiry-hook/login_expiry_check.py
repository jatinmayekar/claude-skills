#!/usr/bin/env python3
"""Warn when the Claude Code login is close to its time limit. Silent otherwise.
Linux: ~/.claude/.credentials.json. macOS: Keychain item "Claude Code-credentials"."""
import json, os, sys, time, datetime, subprocess
DAYS = float(os.environ.get("LOGIN_WARN_DAYS", "3"))
event = "UserPromptSubmit"
try:
    event = json.load(sys.stdin).get("hook_event_name", event)
except Exception:
    pass
def creds():
    try:
        return json.load(open(os.path.expanduser("~/.claude/.credentials.json")))
    except Exception:
        pass
    try:
        out = subprocess.run(["security", "find-generic-password", "-s", "Claude Code-credentials", "-w"],
                             capture_output=True, text=True, timeout=3).stdout
        return json.loads(out)
    except Exception:
        return None
try:
    exp = creds()["claudeAiOauth"]["refreshTokenExpiresAt"] / 1000
except Exception:
    sys.exit(0)
left = (exp - time.time()) / 86400
if left > DAYS:
    sys.exit(0)
when = datetime.datetime.fromtimestamp(exp).strftime("%b %d %H:%M")
msg = f"Claude login expires {when} ({left:.1f} days left). Run /login at the laptop now - it can't be renewed remotely."
print(json.dumps({"systemMessage": msg,
                  "hookSpecificOutput": {"hookEventName": event, "additionalContext": msg}}))
