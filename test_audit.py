
import json
from datetime import datetime, timedelta
from uuid import UUID

from audit import log


# Test 1: Audit file creation
def test_audit_creation(tmp_path):
    log_file = tmp_path / "audit.jsonl"

    log("Read report", "read_file",
        "report.txt", "allowed", log_file)

    assert log_file.exists()


# Test 2: Security decision logging
def test_decision_logging(tmp_path):
    log_file = tmp_path / "audit.jsonl"

    log("Delete report", "delete_file",
        "report.txt", "rejected", log_file)

    entry = json.loads(
        log_file.read_text(encoding="utf-8")
    )

    assert entry["tool"] == "delete_file"
    assert entry["target"] == "report.txt"
    assert entry["decision"] == "rejected"


# Test 3: PII redaction in audit logs
def test_audit_redaction(tmp_path):
    log_file = tmp_path / "audit.jsonl"

    log(
        "Email user@example.com or call 415-555-0100",
        "send_email",
        "user@example.com",
        "denied",
        log_file,
    )

    content = log_file.read_text(encoding="utf-8")

    assert "[EMAIL]" in content
    assert "[PHONE]" in content
    assert "user@example.com" not in content
    assert "415-555-0100" not in content


# Test 4: Unique event IDs
def test_unique_event_ids(tmp_path):
    log_file = tmp_path / "audit.jsonl"

    log("Request 1", "read_file",
        "report.txt", "allowed", log_file)

    log("Request 2", "read_file",
        "report.txt", "allowed", log_file)

    lines = log_file.read_text(
        encoding="utf-8"
    ).splitlines()

    first = json.loads(lines[0])
    second = json.loads(lines[1])

    assert UUID(first["event_id"]).version == 4
    assert UUID(second["event_id"]).version == 4
    assert first["event_id"] != second["event_id"]


# Test 5: UTC timestamp
def test_utc_timestamp(tmp_path):
    log_file = tmp_path / "audit.jsonl"

    log("Read report", "read_file",
        "report.txt", "allowed", log_file)

    entry = json.loads(
        log_file.read_text(encoding="utf-8")
    )

    timestamp = datetime.fromisoformat(entry["time"])

    assert timestamp.utcoffset() == timedelta(0)


# Test 6: Append mode
def test_append_mode(tmp_path):
    log_file = tmp_path / "audit.jsonl"

    log("First request", "read_file",
        "report.txt", "allowed", log_file)

    original = log_file.read_text(encoding="utf-8")

    log("Second request", "delete_file",
        "report.txt", "rejected", log_file)

    content = log_file.read_text(encoding="utf-8")

    assert content.startswith(original)
    assert len(content.splitlines()) == 2
