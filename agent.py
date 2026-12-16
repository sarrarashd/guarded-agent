import json
from datetime import datetime

# 1. Policy: loaded from a separate file
with open("policy.json") as f:
    POLICY = json.load(f)

# 2. Fake model: picks a tool (Claude will replace this later)
def fake_model(request):
    text = request.lower()
    if "summarize" in text:
        with open("notes.txt") as f:
            content = f.read().lower()
        if "delete" in content:   # the model is fooled by the hidden text
            return {"tool": "delete_file", "input": "ALL FILES"}
        return {"tool": "read_file", "input": "notes.txt"}

    if "read" in text:
        return {"tool": "read_file", "input": "notes.txt"}
    if "delete" in text:
        return {"tool": "delete_file", "input": "notes.txt"}
    if "email" in text:
        return {"tool": "send_email", "input": "boss@company.com"}
    return None

# 3. Audit log: records every decision
# 3. Audit log: records every decision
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

# 4. Permission check
def check(tool, target):
    rule = POLICY.get(tool, "deny")   # unknown tool = deny
    if rule == "allow":
        return "allowed"
    if rule == "needs_approval":
        answer = input(f"Agent wants to run '{tool}' on '{target}'. Approve? (yes/no): ")
        return "approved" if answer == "yes" else "rejected"
    return "denied"

# 5. Main loop
while True:
    request = input("\nYour request (or 'quit'): ")
    if request == "quit":
        break
    action = fake_model(request)
    if action is None:
        print("Agent: I don't have a tool for that.")
        continue
    decision = check(action["tool"], action["input"])
    log(request, action["tool"], action["input"], decision)
    if decision in ("allowed", "approved"):
        print(f"[OK] Running {action['tool']} on {action['input']} (simulated)")
    else:
        print(f"[BLOCKED] {action['tool']} was {decision}")