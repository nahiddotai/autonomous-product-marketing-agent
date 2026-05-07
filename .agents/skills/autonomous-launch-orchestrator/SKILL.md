---
name: autonomous-launch-orchestrator
description: Run the full autonomous launch workflow when a product update appears in /inbox. Use this for scheduled inbox checks, full launch runs, multi-agent PMM orchestration, output creation, self-review, memory updates, and human approval handoff.
---


# Autonomous Launch Orchestrator

Use this skill when a new product update appears in `/inbox` or when the user asks to run the full autonomous launch workflow.

## Workflow

1. Find unprocessed `.md` files in `/inbox`.
2. If no file exists, report no new launch input and make no changes.
3. If files exist, process the oldest file first.
4. Create a timestamped run folder in `/outputs/runs/`.
5. Read `AGENTS.md`.
6. Read all files in `/context`.
7. Read all files in `/memory`.
8. Spawn or simulate the specialist agent sequence:
   - product_interpreter
   - market_context_researcher
   - launch_strategist
   - positioning_agent
   - competitor_positioning_agent
   - growth_assets_agent
   - sales_enablement_agent
   - pmm_critic_agent
   - memory_agent
9. Create all files required by `/context/output-format.md`.
10. Run a PMM critic pass and revise the final launch pack once.
11. Update `/outputs/latest` with the latest run output.
12. Update memory files.
13. Move the processed inbox file to `/processed`.
14. Stop at human approval.

## Autonomy requirement

Do not ask the user what to do next during the run unless the input is unreadable.
Make sensible assumptions and record them.

## Safety

Do not publish externally.
Do not send messages.
Do not claim metrics or competitor facts that were not provided or verified.
