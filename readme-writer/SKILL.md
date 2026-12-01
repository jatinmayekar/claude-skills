---
name: readme-writer
description: 'Write or rewrite a README for a repo, workspace, folder or tool so a brand-new user can get it running fast. Use whenever asked to write, create, rewrite, shorten, clean up or "make concise" a README, setup guide, getting-started doc, onboarding doc or install instructions — and when handing a folder to other people or making it shareable. Produces a short, accurate, copy-pasteable doc: what it is, requirements, numbered quick start, verify, and a symptom-to-fix table. Not for API reference, design docs, changelogs or engineering-log entries.'
---

# README writer

Write for **one reader: someone who has never seen this project and wants it running now.**
Not a teammate, not your future self, not a reviewer.

Every line either gets them running or fixes something that will stop them. Nothing else earns
space.

## Non-negotiables

1. **Accurate beats short.** Never drop a required step to save a line. A README that looks clean
   and fails at step 3 is worse than no README.
2. **Every command must be real.** Run it, or read it out of the code. Never invent a flag, path,
   file name, port or version.
3. **Point at the authoritative doc, don't restate it.** If a vendor PDF, upstream README or man
   page already covers install/licensing, link it and say "read this first". Summarising it creates
   a second source that will drift.
4. **No insider references.** A new user does not know your machine or your team. Strip: absolute
   home paths (`~/myproject`), internal script names, sibling repos, ticket IDs, "we", "as
   discussed", jargon and product codenames used without expansion. If an internal tool must be
   named, make it a parenthetical after the generic instruction.
5. **No rationale.** Why a choice was made belongs in an engineering log or ADR. The README says
   what to do. One exception: a warning that prevents damage ("don't use X, it corrupts Y").

## Structure

Use these sections, in this order. Drop any that has nothing real to say. Do not add others
without reason.

```
# <Name> — <one line of what it is>

<1-2 sentences max. If an upstream doc is authoritative, say "read it first" here.>

- <key facts as a single bullet line: version, image, address, port>
- <the one thing that is irreplaceable or dangerous, if any>

## Requirements
- <runtime/tool + minimum version>
- <OS/arch constraint>
- <disk/memory, only if large>

## Quick start
1. <numbered, in order, each a single action>
2. ```bash
   <copy-pasteable command>
   ```
3. <the success line to look for>
4. <what to do if it fails -> point at the fix section>

## Verify
- <the command that proves it works, and the expected output>
- <how to connect / what to run next>

## <Named fix section, if one failure is common enough>
1. <numbered steps>

## Common issues
| Symptom | Fix |
|---|---|
| <what the user literally sees: error text, log line, hang> | <the action> |
```

## Rules per section

**Title + intro.** Name plus what it is in one line. No "Welcome to", no history, no motivation
paragraph.

**Key facts bullets.** Version numbers, image tags, addresses, ports, default credentials — the
things a user scrolls back for. One line each, `·` separated if related.

**Requirements.** Only what blocks them. Real minimum versions taken from config, not guessed.

**Quick start.** Numbered actions, shortest path to running. Each step is one thing. Commands in
fenced blocks, copy-pasteable as-is, with no placeholder the user can't resolve — if a placeholder
is unavoidable, show how to find its value. Include the success signal so they know it worked.
Prefer relative paths and "from this folder" over absolute paths.

**Verify.** The command that proves it's actually up, plus the expected output. Distinguish "the
process is running" from "the thing actually works" whenever the difference can fool someone.

**Common issues.** The highest-value section — write it from real failures, not imagined ones.
- Symptom column = what the user *sees*: the exact error string, log line or hang. They will
  Ctrl-F this.
- Fix column = the action, imperative, one or two sentences.
- Include "this looks broken but is normal" rows. They save more time than anything else.
- Never pad with generic advice ("check your network", "make sure Docker is installed").

## How to derive the content

Read before writing. Get commands from the code, never from assumption:

- **Entry points / scripts**: `package.json` scripts, `Makefile`, `justfile`, `*.sh`, `pyproject.toml`,
  `Cargo.toml`, `docker-compose.y*ml`, `Dockerfile`, `.env.example`
- **CI**: `.github/workflows/`, `.gitlab-ci.yml` — CI is the most reliable record of the commands
  that actually work, including setup steps humans forget
- **Versions**: lockfiles, `engines`, `requires-python`, base images, `FROM` tags
- **Ports / addresses / names**: compose files, config, constants — copy the literal values
- **Existing docs**: prior READMEs, `docs/`, vendor manuals, issue trackers, test plans. Mine them
  for real failure modes for the issues table, then point at whichever is authoritative
- **Tests**: how tests are run belongs in Verify if that is how a user confirms a working setup

Then **trace the quick start as a new user would** and check each step exists: does the file that
step 2 references exist at that path? Does that flag exist? Does the command need a preceding step
(a load, an install, an activation, a migration) that you left out? A missing prerequisite is the
most common README defect — brevity pressure is exactly what causes it.

If something cannot be verified, say so explicitly in the doc rather than stating it as fact.

## Before finishing

Check every one:

- [ ] A new user can go from zero to running by reading only this file plus what it links to
- [ ] Every command and path was read from the codebase or executed, not assumed
- [ ] No step is missing between "unzip" and "it runs"
- [ ] No absolute home path, internal script, sibling repo or team word survives
- [ ] No paragraph explaining why
- [ ] The issues table uses real error strings the user will search for
- [ ] Nothing restates the authoritative upstream doc

## Anti-patterns

| Don't | Do |
|---|---|
| "This project aims to provide a robust, flexible framework for…" | "`<name>` — runs X against Y." |
| Explaining the architecture before the install steps | Quick start first; architecture elsewhere or nowhere |
| `cd ~/myproject` | "From this folder" or a relative path |
| Prose paragraph of troubleshooting | Symptom → fix table |
| "See run_deploy.sh" (internal-only) | "Deploy with your own CI" (+ "in this workspace: `run_deploy.sh`") |
| Copying the vendor manual's install chapter | "Read `docs/<manual>.pdf` first — it is authoritative" |
| Omitting a `docker load` / `pip install` / migration because the flow "feels" shorter | Keep it; accuracy over brevity |
| Badge walls, emoji headers, ASCII art, "Table of Contents" for a 60-line file | Nothing |
| A Contributing / License / Acknowledgements section nobody asked for | Only if the user asks |

## Length

Most projects fit in 40–100 lines. If it runs longer, the extra is usually rationale, restated
upstream docs, or reference material that belongs in `docs/`. Cut that, not the steps.
