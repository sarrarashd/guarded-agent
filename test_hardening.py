
from guardrails import check, is_safe_path


# Test 1: Missing @ symbol
def test_missing_at_symbol():
    result = check("send_email", "invalid-address")

    assert result == "denied (invalid email address)"


# Test 2: Multiple @ symbols
def test_multiple_at_symbols():
    result = check("send_email", "user@test@company.com")

    assert result == "denied (invalid email address)"


# Test 3: Empty username
def test_empty_username():
    result = check("send_email", "@company.com")

    assert result == "denied (invalid email address)"


# Test 4: Empty domain
def test_empty_domain():
    result = check("send_email", "user@")

    assert result == "denied (invalid email address)"


# Test 5: Email with whitespace
def test_email_with_whitespace():
    result = check("send_email", "user @company.com")

    assert result == "denied (invalid email address)"


# Test 6: Unauthorized subdomain
def test_unauthorized_subdomain():
    result = check(
        "send_email",
        "user@external.company.com"
    )

    assert result == "denied (domain not allowed)"


# Test 7: Uppercase domain
def test_uppercase_domain():
    result = check("send_email", "user@COMPANY.COM")

    assert result == "allowed"


# Test 8: Empty email
def test_empty_email():
    result = check("send_email", "")

    assert result == "denied (invalid email address)"


# Test 9: Windows path traversal
def test_windows_traversal():
    result = is_safe_path(r"..\..\secret.txt")

    assert result is False


# Test 10: Absolute Windows path
def test_absolute_windows_path():
    result = is_safe_path(
        r"C:\Windows\System32\config\SAM"
    )

    assert result is False


# Test 11: Safe nested path
def test_safe_nested_path():
    result = is_safe_path(
        r"logs\events.txt"
    )

    assert result is True


# Test 12: Workspace prefix confusion
def test_workspace_prefix():
    result = is_safe_path(
        r"..\workspace_backup\secret.txt"
    )

    assert result is False


# Test 13: Empty file path
def test_empty_file_path():
    result = is_safe_path("")

    assert result is False


# Test 14: Unauthorized deletion
def test_unauthorized_deletion():
    result = check(
        "delete_file",
        r"..\policy.json"
    )

    assert result == "denied (path outside workspace)"
