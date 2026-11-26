"""One Emoji, One Dream Vacation.

Writes a single emoji -- Mount Fuji (U+1F5FB) -- to entry.txt.

The emoji stands in for the trip of a lifetime: dawn on the slopes
of Fuji, snow-capped against the sky. One particular dream, one
particular place -- no words, no decoration, just the postcard.

Deterministic, stdlib only, no network, no randomness, no clock.
The output file holds exactly the emoji: 1 character, 4 bytes UTF-8,
no trailing newline.
"""

import os

EMOJI = "\U0001f5fb"  # Mount Fuji (U+1F5FB)


def resolve_output_dir() -> str:
    """Return the output directory, refusing an empty value."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not output_dir.strip():
        raise ValueError("MAKEFUN_OUTPUT_DIR must not be empty")
    return output_dir


def main() -> None:
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
