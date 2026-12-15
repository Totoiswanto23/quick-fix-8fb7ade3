"""Write the quick-fix status line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Update: the five-minute fix is done; it just needed three days, "
    "a new architecture, and for everyone to stop asking why the login "
    "button now controls the database."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
