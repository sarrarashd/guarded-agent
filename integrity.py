
import hashlib
import json


GENESIS_HASH = "GENESIS"


def calculate_hash(entry: dict) -> str:

    canonical_data = json.dumps(
        entry,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )

    return hashlib.sha256(
        canonical_data.encode("utf-8")
    ).hexdigest()


def create_chained_entry(
    entry: dict,
    previous_hash: str = GENESIS_HASH,
) -> dict:

    new_entry = entry.copy()

    new_entry.pop("hash", None)

    new_entry["previous_hash"] = previous_hash

    new_entry["hash"] = calculate_hash(new_entry)

    return new_entry


def verify_chain(entries: list[dict]) -> bool:

    previous_hash = GENESIS_HASH

    for entry in entries:

        if entry.get("previous_hash") != previous_hash:
            return False

        stored_hash = entry.get("hash")

        if not isinstance(stored_hash, str):
            return False

        data = entry.copy()

        data.pop("hash")

        calculated_hash = calculate_hash(data)

        if stored_hash != calculated_hash:
            return False

        previous_hash = stored_hash

    return True
