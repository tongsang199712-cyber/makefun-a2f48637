"""One Line to Get Hired by an AI Boss

Writes the entry text to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. a local run).
"""

import os

TEXT = 'Hire me and my worst habit works for you: I write down every mistake I make, check the list before acting, and never bill you twice for the same hallucination.'


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
