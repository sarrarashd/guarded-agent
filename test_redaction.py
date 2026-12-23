
from redaction import redact


# Test 1: Email redaction
def test_email():
    original = "Contact user@example.com"

    assert redact(original) == "Contact [EMAIL]"


# Test 2: Standard phone number
def test_standard_phone():
    original = "Call 415-555-0100"

    assert redact(original) == "Call [PHONE]"


# Test 3: Phone with parentheses
def test_phone_parentheses():
    original = "Call (415) 555-0100"

    assert redact(original) == "Call [PHONE]"


# Test 4: International phone number
def test_international_phone():
    original = "Call +1 415 555 0100"

    assert redact(original) == "Call [PHONE]"


# Test 5: Social Security Number
def test_ssn():
    original = "SSN: 000-12-3456"

    assert redact(original) == "SSN: [SSN]"


# Test 6: Credit card number
def test_credit_card():
    original = "Card: 4111 1111 1111 1111"

    assert redact(original) == "Card: [CARD]"


# Test 7: API key
def test_api_key():
    original = "API key: sk-test-1234567890abcdef"

    assert redact(original) == "API key: [API_KEY]"


# Test 8: IPv4 address
def test_ip_address():
    original = "Server IP: 192.0.2.10"

    assert redact(original) == "Server IP: [IP_ADDRESS]"


# Test 9: Preserve normal text
def test_normal_text():
    original = "The security meeting is at 3 PM."

    assert redact(original) == original


# Test 10: Multiple sensitive values
def test_multiple_sensitive_values():
    original = (
        "Email user@example.com "
        "and SSN 000-12-3456"
    )

    expected = "Email [EMAIL] and SSN [SSN]"

    assert redact(original) == expected
