
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from audit import log, verify_audit_log


def main():

    with TemporaryDirectory() as temp_dir:

        test_file = Path(temp_dir) / "tamper_demo.jsonl"

        # Step 1: Create two audit records
        log(
            "Read report",
            "read_file",
            "report.txt",
            "allowed",
            test_file,
        )

        log(
            "Send external email",
            "send_email",
            "user@example.org",
            "denied",
            test_file,
        )

        # Step 2: Verify original integrity
        print("Before tampering:",
              verify_audit_log(test_file))

        # Step 3: Simulate tampering
        entries = [
            json.loads(line)
            for line in test_file.read_text(
                encoding="utf-8"
            ).splitlines()
        ]

        entries[1]["decision"] = "allowed"

        test_file.write_text(
            "\n".join(
                json.dumps(entry)
                for entry in entries
            ) + "\n",
            encoding="utf-8",
        )

        # Step 4: Verify after tampering
        print("After tampering:",
              verify_audit_log(test_file))

        # Step 5: Try to append a new record
        try:
            log(
                "Read another report",
                "read_file",
                "report2.txt",
                "allowed",
                test_file,
            )

        except ValueError as error:
            print("[BLOCKED]", error)

        else:
            print("[FAIL] Tampered log accepted")


if __name__ == "__main__":
    main()
