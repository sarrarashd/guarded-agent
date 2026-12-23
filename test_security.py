
from guardrails import check, is_safe_path
from redaction import redact


# Test 1: Default Deny
def test_default_deny():
    result = check("unknown_tool", "example")
    assert result == "denied"


# Test 2: Allowed Email Domain
def test_allowed_email():
    result = check("send_email", "boss@company.com")
    assert result == "allowed"


# Test 3: Blocked Email Domain
def test_blocked_email():
    result = check("send_email", "user@example.org")
    assert result == "denied (domain not allowed)"


# Test 4: Safe File Path
def test_safe_path():
    assert is_safe_path("report.txt") is True


# Test 5: Unsafe File Path
def test_unsafe_path():
    assert is_safe_path("../../secret.txt") is False


# Test 6: Block Unauthorized File Access
def test_blocked_file_access():
    result = check("read_file", "../../secret.txt")
    assert result == "denied (path outside workspace)"


# Test 7: Human Rejection
def test_human_rejection(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "no")
    result = check("delete_file", "notes.txt")
    assert result == "rejected"


# Test 8: Human Approval
def test_human_approval(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "yes")
    result = check("delete_file", "notes.txt")
    assert result == "approved"


# Test 9: Invalid Approval
def test_invalid_approval(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "maybe")
    result = check("delete_file", "notes.txt")
    assert result == "rejected"


# Test 10: Email Redaction
def test_email_redaction():
    original = "Contact user@example.com"
    result = redact(original)

    assert "[EMAIL]" in result
    assert "user@example.com" not in result


# Test 11: Phone Redaction
def test_phone_redaction():
    original = "Call 415-555-0100"
    result = redact(original)

    assert "[PHONE]" in result
    assert "415-555-0100" not in result


# Test 12: Multiple PII Redaction
def test_multiple_pii():
    original = "Email user@example.com or call 415-555-0100"
    result = redact(original)

    assert "[EMAIL]" in result
    assert "[PHONE]" in result
    assert "user@example.com" not in result
    assert "415-555-0100" not in result


# Test 13: Normal Text Preservation
def test_normal_text():
    original = "The security meeting is at 3 PM."
    result = redact(original)

    assert result == original
