"""DoNotDisturbDeploy: one line about deploying code on a Friday.

It writes the entry line to entry.txt in the output directory. The grader
mounts that directory at /output; OUTPUT_DIR overrides it for local runs.
Standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

LINE = (
    "I deployed Friday at five, set Do Not Disturb, "
    "and heard PagerDuty clear its throat."
)


def main() -> None:
    """Write the single entry line, clearing stale output files first."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clean only the contents: the output directory itself may be a mount.
    for child in output_dir.iterdir():
        if child.is_file():
            child.unlink()
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
