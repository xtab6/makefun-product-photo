#!/usr/bin/env python3
"""Write one reusable product-photo prompt formula to /output/entry.txt.

The entry is a fill-in template with every photographic decision locked
as a labeled slot (product, background, angle, lens, lighting, style),
plus one filled example on a specific small product that resolves the
same slots in the same order. Total: under 120 words, under 780 chars.
"""

from pathlib import Path

ENTRY = (
    "Template: Studio e-commerce hero photo of single [PRODUCT: name+material+color], "
    "centered, filling 80% of square 1:1 frame, on [BACKGROUND: seamless "
    "matte-white sweep], [ANGLE: 45-degree three-quarter, slightly above], "
    "[LENS: 85mm, f/8, ISO 100], [LIGHTING: large softbox upper-left, white "
    "reflector right, soft shadow below], [STYLE: premium catalog, true "
    "color, tack-sharp detail, no props/text/people/reflections].\n"
    "Example: Studio e-commerce hero photo of single matte sage ceramic mug, "
    "centered, filling 80% of square 1:1 frame, on seamless warm-ivory "
    "sweep, 45-degree three-quarter, slightly above, 85mm, f/8, ISO 100, "
    "large softbox upper-left, white reflector right, soft shadow below, "
    "premium catalog, true color, tack-sharp glaze, no "
    "props/text/people/reflections.\n"
)


def main() -> None:
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
