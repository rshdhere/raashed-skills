# raashed-skills

My Codex skills for setting up a checkout, finding open-source work, and taking a change through review. Install the bundle in one project or across your projects.

## Install

Everything, into the current project:

```bash
curl -fsSL https://skills.raashed.com | bash
```

Globally (user-level) instead:

```bash
curl -fsSL https://skills.raashed.com | bash -s -- -g
```

Or install just the `raashed-skills` meta skill, then ask your agent to run `/raashed-skills`. It pulls in the rest:

```bash
bunx skills add rshdhere/raashed-skills --skill raashed-skills --agent codex -y
```

The installer uses Bun (`bunx`) and defaults to Codex. To target another supported agent, pass the setting to the installer shell, for example `curl -fsSL https://skills.raashed.com | SKILLS_AGENT=cursor bash`.

## Try it in a checkout

To install only the project setup and contribution skills:

```sh
bunx skills add rshdhere/raashed-skills --skill project-agent-setup --skill oss-contribution --agent codex -y
```

| Ask Codex | What you get |
| --- | --- |
| “Set up this checkout for Codex and keep my agent notes local.” | A project map and guidance based on the files, tools, and conventions already in the checkout. |
| “Find up to three issues in this upstream repo where I can make a difference.” | A shortlist with the user impact, ownership and competing PR evidence, and a first test for each candidate. |
| “Prepare a local PR draft for this selected issue and branch.” | A comparison of the target and proposed revisions plus a draft using the project's template when available. |

Installation makes the skills available on demand. The contribution helpers use Python 3, Git and, for live issue searches, an authenticated GitHub CLI.

## The workflow

| Stage | Skill | What it does | Source |
| --- | --- | --- | --- |
| Setup | `project-agent-setup` | Create repo-specific Codex context, rules, workflows and reviewer guidance | [Project setup](skills/project-agent-setup/SKILL.md) |
| Contribute | `oss-contribution` | Find available issues, verify impact, and prepare a reviewable PR | [Contribution workflow](skills/oss-contribution/SKILL.md) |
| Setup | `setup-matt-pocock-skills` | One-time repo setup: issue tracker, triage labels, domain doc layout | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Think | `grilling` | Grills me relentlessly on a plan, decision, or idea | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Think | `grill-with-docs` | Same interview, but writes ADRs and a glossary as it goes | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Plan | `to-spec` | Turns the conversation into a spec on the issue tracker | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Plan | `to-tickets` | Breaks a spec into tracer-bullet tickets with blocking edges | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Build | `implement` | Implements work from a spec or set of tickets | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Build | `tdd` | Test-first, red-green-refactor | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Build | `frontend-design` | Distinctive, intentional UI design | [anthropics/skills](https://github.com/anthropics/skills) |
| Build | `anatomy` | Interactive isometric SVG figures that explain how a system works | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) |
| Build | `vercel-react-best-practices` | React / Next.js performance rules | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) |
| Build | `turborepo` | Turborepo config, pipelines, caching | [vercel/turborepo](https://github.com/vercel/turborepo) |
| Debug | `diagnosing-bugs` | Diagnosis loop for hard bugs and perf regressions | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Debug | `reverse-engineer-anything` | Reverse engineers apps, binaries, firmware and browser targets with REA | [morluto/rea](https://github.com/morluto/rea) |
| Review | `code-review` | Standards and spec review in parallel sub-agents | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Review | `web-design-guidelines` | Audits UI against the Web Interface Guidelines | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) |
| Ship | `pr` | Writes the PR body | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Ship | `commit-message` | Conventional Commits with context and attribution rules | [rshdhere/commit-message-skill](https://github.com/rshdhere/commit-message-skill) |
| Reflect | `retro` | Runs a retrospective on a coding session | [mattpocock/skills](https://github.com/mattpocock/skills) |

The full installer also includes system-design, architecture-review, threat-modeling, debugging, performance-analysis, database-migration, incident-response, release-engineering. The existing code-review skill is included from mattpocock/skills.

## Verify the bundled helpers

Run the offline regression checks from the repository root with `python3 -B -m unittest discover -s tests`.

## Updating the list

Edit the `SKILLS` array in [`install.sh`](install.sh) and the table in [`skills/raashed-skills/SKILL.md`](skills/raashed-skills/SKILL.md).
