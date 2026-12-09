#!/usr/bin/env python3
"""Write one short DIY recipe for Madam Moiselle perfume to entry.txt.

Standard library only, no network, no arguments. The output folder comes from
MAKEFUN_OUTPUT_DIR (default /output). The folder is only created and written
into; its permissions and owner are never changed. The recipe names every one
of the twelve public notes with a drop count, gives maceration steps and a
safety note, and stays inside the 280-character gate.
"""
import os
import sys

RECIPE = (
    "Madam Moiselle: 30ml alcohol. Orange 6, mandarin 4, bergamot FCF 4, "
    "orange blossom 3; Turkish rose 5, jasmine 4, ylang ylang 3, mimosa 2; "
    "patchouli 3, white musk 3, vanilla 2, vetiver 2, tonka 1, opoponax 1. "
    "Macerate 3 weeks dark, shake daily, filter. Patch test 24h; flammable."
)

MAX_CHARS = 280


def check(text):
    """Return the text if it passes the entry gate, else raise ValueError."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("text must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("text is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if text != text.strip():
        raise ValueError("text has leading or trailing white space")
    return text


def main():
    text = check(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Read back: the file must hold exactly the recipe, with no trailing newline.
    with open(path, "rb") as f:
        if f.read() != data:
            raise RuntimeError("entry.txt does not match the intended text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
