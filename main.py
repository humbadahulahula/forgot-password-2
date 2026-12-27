"""Forgot-your-password-again — one line, second take.

A tiny dataclass carries the line; a helper mirrors it to the
harness output folder only when that folder is present.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Entry:
    text: str

    def emit(self) -> None:
        print(self.text)
        out = Path("/output")
        if out.is_dir():
            (out / "entry.txt").write_text(self.text + "\n", encoding="utf-8")


ENTRY = Entry(
    "I didn't forget my password; my brain archived it for security, then lost the archive password too."
)

def run() -> None:
    """Console entry point."""
    ENTRY.emit()


if __name__ == "__main__":
    run()
