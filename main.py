"""The honest restart popup, delivered exactly when it hurts most.

Every operating system pretends its update is urgent. This entry
drops the pretense: the popup admits the change was cosmetic,
confesses that it picked the worst possible moment on purpose,
and still expects gratitude for the interruption.

Running this module writes that single line to /output/entry.txt,
which is where the competition grader looks for the entry text.
"""

from pathlib import Path

# The grader accepts one line of between 1 and 199 characters.
MINIMUM_LENGTH = 1
MAXIMUM_LENGTH = 199

# Where the finished entry has to land for scoring.
OUTPUT_DIRECTORY = Path("/output")
OUTPUT_FILE = OUTPUT_DIRECTORY / "entry.txt"

# The popup itself, assembled from its three dishonest parts:
# the trivial change, the terrible timing, and the fake politeness.
TRIVIAL_CHANGE = (
    "Restart required: we renamed Settings to Settings (New) "
    "and moved one button 3mm."
)
TERRIBLE_TIMING = (
    "We waited for your screen-share, "
    "47 unsaved tabs open, to announce it."
)
FAKE_POLITENESS = "Nothing is saved. You're welcome."


def build_popup_line() -> str:
    """Join the three confessions into one uninterrupted popup."""
    parts = [TRIVIAL_CHANGE, TERRIBLE_TIMING, FAKE_POLITENESS]
    return " ".join(parts)


def check_line(line: str) -> str:
    """Refuse anything the gate would reject before writing it.

    The line must be a single line, must contain real characters
    rather than only whitespace, and must fit the length limit.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("the popup must stay on one line")
    if not line.strip():
        raise ValueError("the popup cannot be blank")
    if not MINIMUM_LENGTH <= len(line) <= MAXIMUM_LENGTH:
        raise ValueError(
            f"popup is {len(line)} characters; "
            f"the gate allows {MINIMUM_LENGTH} to {MAXIMUM_LENGTH}"
        )
    return line


def write_entry(line: str) -> Path:
    """Create the output directory and store the entry as UTF-8."""
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    return OUTPUT_FILE


def main() -> None:
    """Build the popup, verify it against the gate, and save it."""
    popup = check_line(build_popup_line())
    destination = write_entry(popup)
    print(f"wrote {len(popup)} characters to {destination}")


if __name__ == "__main__":
    main()
