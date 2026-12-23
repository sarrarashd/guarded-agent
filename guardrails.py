
import json
import os
from pathlib import Path
from rbac import has_permission

# Project directory
BASE_DIR = Path(__file__).resolve().parent


# Load security policy
with open(BASE_DIR / "policy.json", encoding="utf-8") as f:
    POLICY = json.load(f)


# Authorized workspace
SAFE_DIR = os.path.realpath(BASE_DIR / "workspace")


# Path traversal protection
def is_safe_path(target: str) -> bool:

    full = os.path.realpath(
        os.path.join(SAFE_DIR, target)
    )

    return full.startswith(SAFE_DIR + os.sep)


# Permission engine
def check(tool: str, target: str) -> str:

    # 1. Path safety
    if tool in ("read_file", "delete_file"):

        if not is_safe_path(target):
            return "denied (path outside workspace)"

    # 2. Conditional policies
    conditions = POLICY.get(
        "conditions", {}
    ).get(tool, {})

    # 3. Email domain restrictions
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

    # 4. Default deny
    rule = POLICY.get(tool, "deny")

    if rule == "allow":
        return "allowed"

    # 5. Human approval
    if rule == "needs_approval":

        answer = input(
            f"Agent wants to run '{tool}' "
            f"on '{target}'. Approve? (yes/no): "
        )

        if answer.strip().lower() == "yes":
            return "approved"

        return "rejected"

    return "denied"


# Role-based authorization
def authorize(
    role: str,
    tool: str,
    target: str,
) -> str:

    # Check role permissions first
    if not has_permission(role, tool):
        return "denied (role not authorized)"

    # Apply existing security policies
    return check(tool, target)
