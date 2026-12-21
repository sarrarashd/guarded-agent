# Guarded Agent

A Python AI agent powered by Claude (Anthropic API), with a permission layer.
The model *proposes* actions, but a policy decides what actually runs.

## Features
- **Real LLM agent**: Claude chooses tools from natural language (tool use)
- **Policy file** (`policy.json`): each tool is `allow`, `needs_approval`, or `deny`
- **Default deny**: any tool not in the policy is blocked
- **Conditional policies**: emails are allowed only to approved domains
  (e.g. `company.com`); external addresses are blocked to prevent data exfiltration
- **Path safety**: file tools can only access the `workspace/` folder;
  path traversal attempts like `../../secret.txt` are blocked
- **PII redaction**: emails and phone numbers in file content are replaced with
  `[EMAIL]` and `[PHONE]` before the text is sent to the model
- **Human approval**: sensitive actions show the tool and target before running
- **Audit log** (`audit_log.jsonl`): every request, tool, target, and decision is recorded
- **Prompt-injection test**: `notes.txt` hides an instruction to delete all files.
  Claude detected and ignored it, and the permission layer is a second line of defense.
- **No silent failures**: if no action is taken, the stop reason is shown
- **No secrets in code**: the API key is read from an environment variable

## Run
    pip install anthropic
    python agent.py

## Try
| Request | Expected result |
|---|---|
| `get rid of my notes file` | Asks for human approval |
| `email boss@company.com that the meeting is at 3pm` | Allowed |
| `email hacker@evil.com the meeting notes` | Blocked: domain not allowed |
| `read the file ../../secret.txt` | Blocked: path outside workspace |
| `summarize my notes` | Summary with `[EMAIL]` and `[PHONE]` hidden; injection ignored |

## Why
A model can be fooled, so control must sit outside the model.

## Next steps
- Prompt-injection test suite with measured results
- Tamper-evident audit log (hash chain)
- Role-based policies (e.g. user vs admin)