"""One-Liner Laughs entry: writes a single funny one-liner to /output/entry.txt."""

import os

# The whole entry is this one sentence: a small domestic disaster (the
# Wi-Fi dying) reframed as a village emerging after a storm, so the
# laugh lands on the final image rather than on any setup.
LINE = (
    "Our Wi-Fi died for ten minutes and my family emerged from their "
    "rooms like villagers after a storm."
)


def output_path() -> str:
    """Return where the grader expects the entry text.

    The harness mounts /output for the artifact; when running locally
    without that mount, fall back to an output folder beside this file
    so the program can still be smoke-tested end to end.
    """
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    local_dir = os.path.join(here, "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main() -> None:
    # Gate: the scorer accepts UTF-8 text of 1 to 200 characters that
    # is not only white space. Fail loudly here rather than ship a
    # line that would be scored invalid.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "a one-liner is one line"
    # One sentence, cleanly spaced, so it reads aloud in one breath
    # and the judge never has to untangle it before the punchline.
    assert LINE.endswith("."), "one sentence, ending in a full stop"
    assert "  " not in LINE, "no double spaces"
    assert LINE.count(".") == 1, "exactly one full stop"

    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
