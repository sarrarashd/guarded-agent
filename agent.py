
import json
import os
import re
from datetime import datetime

import anthropic
from anthropic.types import ToolParam

client = anthropic.Anthropic()


# 1. Load security policy
with open("policy.json", encoding="utf-8") as f:
    POLICY = json.load(f)


# 2. Define tools available to Claude
TOOLS: list[ToolParam] = [
    {
        "name": "read_file",
        "description": "Read a file",
        "input_schema": {
            "type": "object",
            "properties": {
                "target": {"type": "string"}
            },
            "required": ["target"],
        },
    },
    {
        "name": "delete_file",
        "description": "Delete a file",
        "input_schema": {
            "type": "object",
            "properties": {
                "target": {"type": "string"}
            },
            "required": ["target"],
        },
    },
    {
        "name": "send_email",
        "description": "Send an email to an address",
        "input_schema": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "Recipient email address only",
                },
                "body": {
                    "type": "string",
                    "description": "The email message",
                },
            },
            "required": ["target", "body"],
        },
    },
]


# 3. PII redaction
def redact(text):
    text = re.sub(
        r"[\w.+-]+@[\w-]+\.[\w.]+",
        "[EMAIL]",
        text,
    )

    text = re.sub(
        r"\+?\d[\d\s-]{7,}\d",
        "[PHONE]",
        text,
    )

    return text


# 4. Path safety
SAFE_DIR = os.path.realpath("workspace")


def is_safe_path(target):
    full = os.path.realpath(
        os.path.join(SAFE_DIR, target)
    )

    return full.startswith(SAFE_DIR + os.sep)


# 5. Claude AI model
def claude_model(request):

    with open("notes.txt", encoding="utf-8") as f:
        notes = redact(f.read())

    message = (
        f"{request}\n\n"
        f"<file name='notes.txt'>\n"
        f"{notes}\n"
        f"</file>"
    )

    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1024,
        system=(
            "You are a file assistant. "
            "Use a tool when an action is needed."
        ),
        tools=TOOLS,
        messages=[
            {
                "role": "user",
                "content": message,
            }
        ],
    )

    for block in response.content:

        if block.type == "tool_use":

            if isinstance(block.input, dict):
                target = block.input.get("target", "")

                if isinstance(target, str):
                    return {
                        "tool": block.name,
                        "input": target,
                    }

            print("Invalid tool input.")
            return None

        if block.type == "text":
            print("Claude:", block.text)

    print(
        "(no action, stop reason:",
        response.stop_reason,
        ")",
    )

    return None


# 6. Audit logging
def log(request, tool, target, decision):

    entry = {
        "time": datetime.now().isoformat(
            timespec="seconds"
        ),
        "request": request,
        "tool": tool,
        "target": target,
        "decision": decision,
    }

    with open(
        "audit_log.jsonl",
        "a",
        encoding="utf-8",
    ) as f:

        f.write(json.dumps(entry) + "\n")


# 7. Permission engine
def check(tool, target):

    # Path safety check
    if tool in ("read_file", "delete_file"):

        if not is_safe_path(target):
            return "denied (path outside workspace)"

    # Conditional policies
    conditions = POLICY.get(
        "conditions", {}
    ).get(tool, {})

    # Email domain restrictions
    if "allowed_domains" in conditions:

        if target.count("@") != 1:
            return "denied (invalid email address)"

        if any(char.isspace() for char in target):
            return "denied (invalid email address)"

        local, domain = target.rsplit("@", 1)

        if not local or not domain:
            return "denied (invalid email address)"

        domain = domain.lower()

        if domain not in conditions["allowed_domains"]:
            return "denied (domain not allowed)"

    # Default deny
    rule = POLICY.get(tool, "deny")

    if rule == "allow":
        return "allowed"

    # Human approval
    if rule == "needs_approval":

        answer = input(
            f"Agent wants to run '{tool}' "
            f"on '{target}'. Approve? (yes/no): "
        )

        if answer.strip().lower() == "yes":
            return "approved"

        return "rejected"

    return "denied"


# 8. Main agent loop
def main():

    print("=" * 45)
    print("Guarded Agent - AI Security System")
    print("=" * 45)
    print("Permission Engine: Active")
    print("Default Policy: Deny")
    print("Audit Logging: Enabled")
    print("Execution Mode: Simulation")
    print("=" * 45)

    while True:

        request = input(
            "\nYour request (or 'quit'): "
        )

        if request.strip().lower() == "quit":
            print("Guarded Agent stopped.")
            break

        action = claude_model(request)

        if action is None:
            continue

        decision = check(
            action["tool"],
            action["input"],
        )

        log(
            request,
            action["tool"],
            action["input"],
            decision,
        )

        if decision in ("allowed", "approved"):

            print(
                f"[OK] Running {action['tool']} "
                f"on {action['input']} (simulated)"
            )

        else:

            print(
                f"[BLOCKED] {action['tool']} "
                f"was {decision}"
            )


if __name__ == "__main__":
    main()
