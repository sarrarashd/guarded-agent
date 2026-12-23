
import re
import ipaddress


# Sensitive data detection patterns

API_KEY_PATTERN = (
    r"\bsk-[A-Za-z0-9_-]{10,}\b"
)

EMAIL_PATTERN = (
    r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"
)

SSN_PATTERN = (
    r"\b\d{3}-\d{2}-\d{4}\b"
)

CARD_PATTERN = (
    r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)"
)

PHONE_PATTERN = (
    r"(?<!\w)"
    r"(?:\+1[ .-]?)?"
    r"(?:\(\d{3}\)|\d{3})"
    r"[ .-]?\d{3}[ .-]?\d{4}"
    r"(?!\w)"
)

IP_PATTERN = (
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
)


def redact_ip(match: re.Match) -> str:
    """Validate and redact IPv4 addresses."""

    value = match.group(0)

    try:
        ipaddress.IPv4Address(value)
        return "[IP_ADDRESS]"

    except ValueError:
        return value


def redact(text: str) -> str:
    """Redact supported sensitive data patterns."""

    # 1. API keys
    text = re.sub(
        API_KEY_PATTERN,
        "[API_KEY]",
        text,
    )

    # 2. Email addresses
    text = re.sub(
        EMAIL_PATTERN,
        "[EMAIL]",
        text,
    )

    # 3. Social Security Numbers
    text = re.sub(
        SSN_PATTERN,
        "[SSN]",
        text,
    )

    # 4. IPv4 addresses
    text = re.sub(
        IP_PATTERN,
        redact_ip,
        text,
    )

    # 5. Credit card candidates
    text = re.sub(
        CARD_PATTERN,
        "[CARD]",
        text,
    )

    # 6. Phone numbers
    text = re.sub(
        PHONE_PATTERN,
        "[PHONE]",
        text,
    )

    return text
