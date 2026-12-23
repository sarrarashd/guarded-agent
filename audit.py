
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from redaction import redact
from integrity import (
    GENESIS_HASH,
    create_chained_entry,
    verify_chain,
)


BASE_DIR = Path(__file__).resolve().parent

AUDIT_FILE = BASE_DIR / "audit_chain.jsonl"


# 1. Read existing audit entries
def load_entries(log_file: Path) -> list[dict]:

    if not log_file.exists():
        return []

    entries = []

    with log_file.open("r", encoding="utf-8") as f:
        for line in f:
            entry = json.loads(line)

            if not isinstance(entry, dict):
                raise ValueError("Invalid audit entry")

            entries.append(entry)

    return entries


# 2. Secure audit logging
def log(
    request: str,
    tool: str,
    target: str,
    decision: str,
    log_file: Path = AUDIT_FILE,
) -> None:

    entries = load_entries(log_file)

    # Verify existing chain before appending
    if not verify_chain(entries):
        raise ValueError(
            "Audit integrity verification failed"
        )

    # Find the previous hash
    previous_hash = (
        entries[-1]["hash"]
        if entries
        else GENESIS_HASH
    )

    # Create the audit event
    entry = {
        "event_id": str(uuid4()),
        "time": datetime.now(timezone.utc).isoformat(
            timespec="seconds"
        ),
        "request": redact(request),
        "tool": redact(tool),
        "target": redact(target),
        "decision": redact(decision),
    }

    # Add cryptographic hashes
    chained_entry = create_chained_entry(
        entry,
        previous_hash,
    )

    # Append the event
    with log_file.open("a", encoding="utf-8") as f:
        f.write(json.dumps(chained_entry) + "\n")


# 3. Verify audit log integrity
def verify_audit_log(
    log_file: Path = AUDIT_FILE,
) -> bool:

    if not log_file.is_file():
        return False

    try:
        entries = load_entries(log_file)
        return bool(entries) and verify_chain(entries)

    except (ValueError, OSError, TypeError):
        return False
