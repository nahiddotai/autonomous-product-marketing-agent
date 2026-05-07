# Autonomy Rubric

The demo should visibly prove autonomy.

## Must show

- Trigger: new file in `/inbox`
- Autonomous decision: launch tier selected without step-by-step prompting
- Multi-agent workflow: specialist agents contribute outputs
- Self-critique: PMM critic finds and fixes issues
- Memory: previous launches/rejected angles updated
- Human approval: final stop before external publishing

## Judge-facing explanation

This is autonomous because it does not wait for a user to ask for each step.
It observes a trigger, plans the workflow, delegates to specialists, creates artifacts, reviews its own work, updates memory, and stops at a safe approval boundary.
