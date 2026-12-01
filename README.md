# claude-skills

Reusable skills and hooks I use with Claude. Each folder is one skill or hook.

## Skills
- **[credit-card-benefits](credit-card-benefits/)**: tells you which card to use for a purchase and what it covers. Fill it with your own card's benefits (see `HOW-TO-FILL.md`).
- **[readme-writer](readme-writer/)**: writes or rewrites a README so a brand-new user can get the project running fast.

## Hooks
- **[login-expiry-hook](login-expiry-hook/)**: warns in Claude Code 3 days before your login expires. Setup steps are in its README.

## How to use a skill
1. Download the skill's folder.
2. Fill in any `[BRACKETS]` in `SKILL.md` (each skill explains how).
3. Add it to Claude: zip the folder and upload it in **Settings > Capabilities > Skills**, or in Claude Code copy the folder to `~/.claude/skills/`.
4. Use it: type `/` plus the skill name, e.g. `/credit-card-benefits`, then your question.
