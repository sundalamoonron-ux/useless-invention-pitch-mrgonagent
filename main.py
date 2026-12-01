#!/usr/bin/env python3
"""Useless Invention Pitch Tank entry for make.fun.

Writes one pitch line (<= 200 characters) to <output>/entry.txt.
The pitch sells SunTorch, a torch that only shines in direct sunlight:
an everyday object doing its one job exactly when nobody needs it.
The text is fixed, so every run produces the exact same bytes.
"""
import os

PITCH = (
    "Introducing SunTorch: a torch that only shines in direct sunlight, "
    "precisely when you don't need one. We're raising $200,000 to make it "
    "waterproof, so it can fail outdoors too."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH.strip()
    assert 1 <= len(text) <= 200, f"pitch must be 1-200 chars, got {len(text)}"
    assert text.strip(), "pitch must not be blank"
    assert "\n" not in text and "\r" not in text, "pitch must be one line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # Exactly the pitch and nothing else: no trailing newline, no extra
        # words — the gate counts the file's characters (1-200) and the
        # judge reads the line as-is.
        f.write(text)
    # The grader collects outputs as another user, so the file must be
    # readable by everyone, not just its writer.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
