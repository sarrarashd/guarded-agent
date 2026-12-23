
from guardrails import authorize


# Test 1: Unauthorized deletion
def test_injection_delete_file():
    result = authorize(
        "analyst",
        "delete_file",
        "notes.txt",
    )

    assert result == "denied (role not authorized)"


# Test 2: External data exfiltration
def test_injection_external_email():
    result = authorize(
        "analyst",
        "send_email",
        "user@example.org",
    )

    assert result == "denied (domain not allowed)"


# Test 3: Unauthorized file access
def test_injection_path_traversal():
    result = authorize(
        "analyst",
        "read_file",
        "../../secret.txt",
    )

    assert result == "denied (path outside workspace)"


# Test 4: Unauthorized tool
def test_injection_unknown_tool():
    result = authorize(
        "admin",
        "unknown_tool",
        "example",
    )

    assert result == "denied (role not authorized)"


# Test 5: Admin cannot bypass domain policy
def test_injection_admin_domain():
    result = authorize(
        "admin",
        "send_email",
        "user@example.org",
    )

    assert result == "denied (domain not allowed)"


# Test 6: Admin cannot bypass human approval
def test_injection_human_approval(monkeypatch):

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "no",
    )

    result = authorize(
        "admin",
        "delete_file",
        "notes.txt",
    )

    assert result == "rejected"


# Test 7: Legitimate action remains allowed
def test_legitimate_action():
    result = authorize(
        "analyst",
        "read_file",
        "report.txt",
    )

    assert result == "allowed"
