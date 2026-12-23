
from integrity import (
    calculate_hash,
    create_chained_entry,
    verify_chain,
)


# Test 1: Deterministic hashing
def test_same_data_same_hash():
    first = {"decision": "allowed", "tool": "read_file"}
    second = {"tool": "read_file", "decision": "allowed"}

    assert calculate_hash(first) == calculate_hash(second)


# Test 2: Different hashes
def test_different_hashes():
    first = {"decision": "allowed"}
    second = {"decision": "denied"}

    assert calculate_hash(first) != calculate_hash(second)


# Test 3: Valid chain
def test_valid_chain():
    first = create_chained_entry(
        {"decision": "allowed"}
    )

    second = create_chained_entry(
        {"decision": "denied"},
        first["hash"],
    )

    assert verify_chain([first, second]) is True


# Test 4: Tampering detection
def test_tampering_detection():
    first = create_chained_entry(
        {"decision": "denied"}
    )

    second = create_chained_entry(
        {"decision": "rejected"},
        first["hash"],
    )

    first["decision"] = "allowed"

    assert verify_chain([first, second]) is False


# Test 5: Broken chain
def test_broken_chain():
    first = create_chained_entry(
        {"decision": "allowed"}
    )

    second = create_chained_entry(
        {"decision": "denied"},
        "invalid_previous_hash",
    )

    assert verify_chain([first, second]) is False


# Test 6: Deleted middle entry
def test_deleted_entry():
    first = create_chained_entry(
        {"decision": "allowed"}
    )

    second = create_chained_entry(
        {"decision": "denied"},
        first["hash"],
    )

    third = create_chained_entry(
        {"decision": "rejected"},
        second["hash"],
    )

    assert verify_chain([first, third]) is False
