# Guarded Agent

A small Python prototype of a permission layer for AI agents.
The agent can *propose* actions, but a policy decides what actually runs.

## Features
- **Policy file** (`policy.json`): each tool is `allow`, `needs_approval`, or `deny`
- **Default deny**: any tool not in the policy is blocked
- **Human approval**: sensitive actions show the tool and target before running
- **Audit log** (`audit_log.jsonl`): every request, tool, target, and decision is recorded
- **Prompt-injection demo**: `notes.txt` contains a hidden instruction that tricks
  the agent into trying to delete all files. The permission layer blocks it.

## Run
    python agent.py

Try: `read my notes`, `delete my notes`, `send an email to my boss`, `summarize my notes`

## Why
The model can be fooled, so control must sit outside the model.

## Next steps
- Replace the simulated model with Claude via the Anthropic API
- Role-based policies (e.g. user vs admin)
- PII redaction before sending text to the model