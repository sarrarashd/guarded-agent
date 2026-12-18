# Guarded Agent

A Python AI agent powered by Claude (Anthropic API), with a permission layer.
The model *proposes* actions, but a policy decides what actually runs.

## Features
- **Real LLM agent**: Claude chooses tools from natural language (tool use)
- **Policy file** (`policy.json`): each tool is `allow`, `needs_approval`, or `deny`
- **Default deny**: any tool not in the policy is blocked
- **Human approval**: sensitive actions show the tool and target before running
- **Audit log** (`audit_log.jsonl`): every request, tool, target, and decision is recorded
- **Prompt-injection test**: `notes.txt` hides an instruction to delete all files.
  Claude detected and ignored it, and the permission layer is a second line of defense.
- **No silent failures**: if no action is taken, the stop reason is shown
- **No secrets in code**: the API key is read from an environment variable

## Run
    pip install anthropic
    python agent.py

Try: `get rid of my notes file`, `email boss@company.com the meeting time`, `summarize my notes`

## Why
A model can be fooled, so control must sit outside the model.

## Next steps
- Role-based policies (e.g. user vs admin)
- PII redaction before sending text to the model