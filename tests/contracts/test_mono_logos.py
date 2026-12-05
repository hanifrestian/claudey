"""The admin UI's mono-logo list must match the single-colour SVGs on disk."""

import re
from pathlib import Path

STATIC = Path(__file__).resolve().parents[2] / "src/claudey/api/admin_static"
LOGOS = STATIC / "logos"
MONO_TS = STATIC / "admin-ui/src/components/app/providers/mono-logos.ts"
EXPLICIT_COLOUR = re.compile(
    r'(fill|stroke|stop-color)\s*[:=]\s*"?\s*(#|rgb|url\()', re.I
)


def _mono_logo_ids_on_disk() -> set[str]:
    ids: set[str] = set()
    for svg in LOGOS.glob("*.svg"):
        if svg.stem.startswith("_"):
            continue
        text = svg.read_text(encoding="utf-8")
        if "currentColor" in text and not EXPLICIT_COLOUR.search(text):
            ids.add(svg.stem)
    return ids


def test_mono_logo_list_matches_single_colour_svgs() -> None:
    listed = set(re.findall(r'^\s*"([a-z0-9_]+)",$', MONO_TS.read_text(), re.M))

    assert listed == _mono_logo_ids_on_disk()
