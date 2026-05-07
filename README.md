# Autonomous Product Marketing Agent

A Codex-ready autonomous launch system for AI startups, indie builders, and AI agencies.

The agent watches `/inbox` for a new product update, then autonomously turns it into a launch-ready growth package using a multi-agent PMM workflow.

## What this proves for the hackathon

1. **AI-nativeness**: The system is not a chatbot. It is an autonomous workflow with a trigger, subagents, memory, self-review, and approval gates.
2. **Creativity & ambition**: It turns messy product shipping into distribution, sales enablement, positioning, and growth assets.
3. **Does it work?**: Drop a product update into `/inbox`, run the Codex automation, and outputs are created in `/outputs`.
4. **Code quality / system quality**: Durable operating files, repo-scoped skills, project-scoped custom agents, memory files, clear guardrails, and demo prompts are included.

## Fast demo flow

1. Open this folder in Codex Desktop.
2. Paste the contents of `CODEX_FIRST_RUN_PROMPT.md` into Codex.
3. After Codex confirms the project is understood, paste `CODEX_AUTOMATION_PROMPT.md` to create the recurring automation.
4. For the demo, copy `demo_inputs/ai-agency-crm-product-update.md` into `/inbox`.
5. Let the automation run, or ask Codex to run the workflow once immediately.
6. Open `/outputs/latest/09-final-launch-pack.md` and `/outputs/latest/08-self-review.md`.
7. Show `/memory/previous-launches.md` has been updated.

## Trigger

Prototype trigger: a new markdown file appears in `/inbox`.

Production trigger later: Linear issue, GitHub issue, Notion product update, changelog entry, Slack message, founder note, or voice note transcript.

## Human in the loop

The agent does not publish externally. It stops at `human approval required` after creating the launch pack.

This is deliberate: it is autonomous in the thinking and execution loop, but safe around public release.
