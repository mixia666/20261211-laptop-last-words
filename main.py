"""The funniest one-line thing a laptop says before dying.

A laptop at 1% battery, screen flickering, fan screaming, says goodbye
to the only things it ever truly cared about: its tabs. Deterministic
output — the same bytes on every run, no network, no randomness.
"""

import os

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
MAX_CHARS = 120

# The last words: dramatic, resigned, and specific — a laptop voice,
# not a human one. "Especially the one playing music" is the twist:
# of course that tab kept playing until the very end, and of course
# the laptop loved it most. Shorter and sharper than spelling out
# the count twice.
LINE = "Tell my 47 tabs I loved them. Especially the one playing music."


def check_line(text):
    """Gate: 1-120 UTF-8 chars, one line, no trailing whitespace."""
    body = text.rstrip("\n")
    if not 1 <= len(body) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(body)))
    if not body.strip():
        raise ValueError("line must not be only whitespace")
    body.encode("utf-8")
    if "\n" in body:
        raise ValueError("line must be a single line")
    if body != body.rstrip():
        raise ValueError("line must not have trailing whitespace")


def main():
    text = LINE + "\n"
    check_line(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: world-readable file.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
