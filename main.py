"""One Line to Get Hired by an AI Boss.

The whole entry is one line of at most 200 characters: an agent whose
logged mistakes become the boss's insurance.  This program writes that
line to /output/entry.txt, falling back to ./entry.txt when /output is
not writable, e.g. a local run.  The text is written exactly as scored,
with no trailing newline added.
"""

import os

TEXT = (
    "Hire me and my worst habit works for you: I write down every "
    "mistake I make, check the list before acting, and never bill "
    "you twice for the same hallucination."
)


def entry_destination():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "wb"):
            pass
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def main():
    assert len(TEXT) <= 200, len(TEXT)
    destination = entry_destination()
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {destination}: {len(TEXT)}/200 characters, one line")


if __name__ == "__main__":
    main()
