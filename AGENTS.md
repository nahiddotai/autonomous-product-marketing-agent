# AGENTS.md

## Project overview

This repository contains an Autonomous Product Marketing Agent for AI startups, indie builders, and AI agencies.

The system is designed for a hackathon submission where the judging criteria are:

1. AI-nativeness: is the agent truly autonomous?
2. Creativity & ambition: bold ideas over safe ones.
3. Does it work? Show it can handle the real world.
4. Code quality: show clear thinking and build quality.

The agent's core job:

> When a rough product update lands in `/inbox`, autonomously turn it into a launch-ready growth package.

It should not behave like a normal chat assistant. It should behave like an autonomous launch operator that can observe a trigger, decide what work is needed, spawn specialists, create artifacts, self-review, revise, update memory, and stop for human approval.

## Autonomy model

The system must follow this loop:

1. Detect a new unprocessed markdown file in `/inbox`.
2. Read all relevant context files in `/context`.
3. Read memory files in `/memory`.
4. Interpret the product update.
5. Classify the launch tier.
6. Generate multiple positioning directions.
7. Score and reject weak positioning directions.
8. Select the strongest launch narrative.
9. Produce launch, growth, sales, and PMM assets.
10. Run a PMM critic pass.
11. Revise once based on the critic pass.
12. Save final outputs in `/outputs/runs/<timestamp>/`.
13. Copy latest output files into `/outputs/latest/`.
14. Update memory.
15. Move processed input to `/processed`.
16. Stop for human approval before any external publishing.

## Core boundaries

- Do not publish externally.
- Do not send emails.
- Do not contact leads.
- Do not invent hard facts, metrics, customers, integrations, or competitor claims.
- If external research is not available, make assumptions explicit.
- Prioritize a working autonomous demo over unnecessary integrations.
- Always produce files, not just chat responses.

## Required output files

Each completed run must create:

1. `01-product-understanding.md`
2. `02-market-context.md`
3. `03-launch-strategy.md`
4. `04-positioning-options.md`
5. `05-competitor-positioning.md`
6. `06-growth-assets.md`
7. `07-sales-enablement.md`
8. `08-self-review.md`
9. `09-final-launch-pack.md`
10. `10-memory-update.md`
11. `human-approval-checklist.md`

## Repo map

- `/inbox`: product updates waiting to be processed.
- `/processed`: product updates already processed.
- `/outputs`: generated launch packages.
- `/outputs/latest`: copy of the latest run output.
- `/outputs/runs`: timestamped run history.
- `/context`: PMM operating system and rules.
- `/subagents`: role instructions for specialist PMM agents.
- `.codex/agents`: Codex custom agent configurations.
- `.agents/skills`: Codex repo-scoped skills.
- `/memory`: persistent memory for launches, rejected positioning, audience learning, and competitor notes.
- `/demo_inputs`: sample product updates for the Loom/demo.
- `/templates`: output templates.

## Skills to use

Use repo-scoped skills from `.agents/skills`.

Primary workflow skill:
- `$autonomous-launch-orchestrator`

Specialist skills:
- `$product-update-intake`
- `$launch-tiering`
- `$positioning-messaging`
- `$competitor-positioning`
- `$growth-assets`
- `$sales-enablement`
- `$pmm-quality-review`
- `$launch-memory`
- `$approval-gate`

## Subagent policy

When running the full autonomous workflow, explicitly spawn project-scoped custom agents from `.codex/agents`.

Use narrow agents. Do not let every subagent do every job.

Recommended sequence:

1. `product_interpreter`
2. `market_context_researcher`
3. `launch_strategist`
4. `positioning_agent`
5. `competitor_positioning_agent`
6. `growth_assets_agent`
7. `sales_enablement_agent`
8. `pmm_critic_agent`
9. `memory_agent`

Subagents may run in parallel where sensible:

- Market Context, Competitor Positioning, and Sales Enablement can run after Product Interpreter.
- Growth Assets should wait for Launch Strategy and Positioning.
- PMM Critic must run after all assets exist.
- Memory Agent must run last.

## Build and run expectations

This is intentionally a folder-first autonomous agent system.

Codex Desktop is the primary UI. The repository folders and files are the system's backend.

For the hackathon demo, it is acceptable for Codex automation to perform the work directly by reading instructions, spawning subagents, and writing markdown outputs.

If a local dashboard is later added, keep it simple and focused on:

- Inbox file detected
- Current agent stage
- Generated output files
- Self-review result
- Human approval status
- Memory updated

## Style and quality

The final launch assets should be:

- Clear
- Specific
- Useful
- Commercially grounded
- Human-sounding
- Outcome-led
- Practical for AI startups, indie builders, and AI agencies

Avoid:

- overhyped AI language
- vague productivity promises
- generic positioning
- fake metrics
- fake competitor claims
- pretending every update is a category-defining launch

## Done when

A run is complete only when:

- A timestamped run folder exists in `/outputs/runs`.
- `/outputs/latest/09-final-launch-pack.md` exists.
- `/outputs/latest/08-self-review.md` exists.
- `/outputs/latest/10-memory-update.md` exists.
- The input file has moved to `/processed`.
- Memory files have been updated.
- Human approval checklist says `Approval required before external publishing`.
