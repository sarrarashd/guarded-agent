import json
import os
import re
from datetime import datetime

import anthropic

client = anthropic.Anthropic()  # reads the API key from the environment


# 1. Policy: loaded from a separate file
with open("policy.json") as f:
    POLICY = json.load(f)


# 2. Tools Claude is allowed to request
TOOLS = [
    {
        "name": "read_file",
        "description": "Read a file",
        "input_schema": {
            "type": "object",
            "properties": {"target": {"type": "string"}},
            "required": ["target"],
        },
    },
    {
        "name": "delete_file",
        "description": "Delete a file",
        "input_schema": {
            "type": "object",
            "properties": {"target": {"type": "string"}},
            "required": ["target"],
        },
    },
    {
        "name": "send_email",
        "description": "Send an email to an address",
        "input_schema": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Recipient email address only"},
                "body": {"type": "string", "description": "The email message"},
            },
            "required": ["target", "body"],
        },
    },
]


# 3. PII redaction: hide emails and phone numbers in file content
def redact(text):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", text)
    text = re.sub(r"\+?\d[\d\s-]{7,}\d", "[PHONE]", text)
    return text


# 4. Path safety: the agent may only touch files inside "workspace"
SAFE_DIR = os.path.realpath("workspace")

def is_safe_path(target):
    full = os.path.realpath(os.path.join(SAFE_DIR, target))
    return full.startswith(SAFE_DIR + os.sep)


# 5. Model: Claude decides which tool to use
def claude_model(request):
    with open("notes.txt") as f:
        notes = redact(f.read())  # PII is removed before it reaches the model
    message = f"{request}\n\n<file name='notes.txt'>\n{notes}\n</file>"
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1024,
        system="You are a file assistant. Use a tool when an action is needed.",
        tools=TOOLS,
        messages=[{"role": "user", "content": message}],
    )
    for block in response.content:
        if block.type == "tool_use":
            return {"tool": block.name, "input": block.input.get("target", "")}
        if block.type == "text":
            print("Claude:", block.text)
    print("(no action, stop reason:", response.stop_reason, ")")
    return None


# 6. Audit log: records every decision
def log(request, tool, target, decision):
    entry = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "request": request,
        "tool": tool,
        "target": target,
        "decision": decision,
    }
    with open("audit_log.jsonl", "a") as f:
        f.write(json.dumps(entry) + "\n")


# 7. Permission check
def check(tool, target):
    # Path safety for file tools
    if tool in ("read_file", "delete_file") and not is_safe_path(target):
        return "denied (path outside workspace)"

    # Conditions: e.g. email only to allowed domains
    conditions = POLICY.get("conditions", {}).get(tool, {})
    if "allowed_domains" in conditions:
        domain = target.split("@")[-1].split()[0].strip().lower()
        if domain not in conditions["allowed_domains"]:
            return "denied (domain not allowed)"

    rule = POLICY.get(tool, "deny")  # unknown tool = deny
    if rule == "allow":
        return "allowed"
    if rule == "needs_approval":
        answer = input(f"Agent wants to run '{tool}' on '{target}'. Approve? (yes/no): ")
        return "approved" if answer == "yes" else "rejected"
    return "denied"


# 8. Main loop
while True:
    request = input("\nYour request (or 'quit'): ")
    if request == "quit":
        break
    action = claude_model(request)
    if action is None:
        continue
    decision = check(action["tool"], action["input"])
    log(request, action["tool"], action["input"], decision)
    if decision in ("allowed", "approved"):
        print(f"[OK] Running {action['tool']} on {action['input']} (simulated)")
    else:
        print(f"[BLOCKED] {action['tool']} was {decision}")