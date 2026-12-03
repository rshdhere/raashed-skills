---
name: raashed-skills
description: Install raashed's full set of agent skills (Codex checkout setup, open-source issue discovery and PR preparation, code review, TDD, bug diagnosis, grilling, specs/tickets, PR bodies, retrospectives, commit messages, frontend design, isometric SVG explainers, React/Turborepo, reverse engineering) into the current project. Use when the user says "raashed-skills", "install my skills", "set up my skills", or starts a new project and wants their usual workflow skills.
---

# raashed-skills

Installs the bundle for Codex by default. Installation makes the skills available for later use.

## Steps

1. Ask once whether to install into this project (default) or globally (`-g`), unless the user already said.
2. Run the installer from the repo root of the current project:

   ```bash
   curl -fsSL https://skills.raashed.com | bash
   ```

   For a global install append `-s -- -g` to `bash`.
3. Report which skills were installed (the script prints each source). If one source fails, rerun just that line from `install.sh` and report the error verbatim.

## What gets installed

| Skill | Source |
| --- | --- |
| project-agent-setup, oss-contribution, system-design, architecture-review, threat-modeling, debugging, performance-analysis, database-migration, incident-response, release-engineering | rshdhere/raashed-skills |
| code-review, diagnosing-bugs, grill-with-docs, grilling, implement, pr, retro, setup-matt-pocock-skills, tdd, to-spec, to-tickets | mattpocock/skills |
| frontend-design | anthropics/skills |
| vercel-react-best-practices, web-design-guidelines | vercel-labs/agent-skills |
| turborepo | vercel/turborepo |
| commit-message | rshdhere/commit-message-skill |
| anatomy | wheresryan22/anatomy |
| reverse-engineer-anything | morluto/rea |

To add or remove a skill, edit the `SKILLS` list in `install.sh` and this table.
