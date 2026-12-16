import json
from pathlib import Path

ICONS_FILE = Path(__file__).parent / "static" / "lucide" / "icons.json"
_data = json.loads(ICONS_FILE.read_text())
LUCIDE_VERSION = _data["version"]
ICON_MARKUP = {name: entry[0] for name, entry in _data["icons"].items()}

# Folders may still store older Lucide names after renames.
for alias, current in {
    # 1.64
    "archive-restore": "archive-arrow-up",
    "circle-parking": "circle-letter-p",
    "circle-parking-off": "circle-letter-p-off",
    "square-m": "square-letter-m",
    "square-parking": "square-letter-p",
    "square-parking-off": "square-letter-p-off",
    # 1.64 → 1.89 (lucide-static font aliases / official merges)
    "accessibility": "person-wheelchair-mobility",
    "badge-alert": "badge-exclamation-point",
    "battery-warning": "battery-exclamation-point",
    "bike": "person-cycling",
    "book-alert": "book-exclamation-point",
    "circle-alert": "circle-exclamation-point",
    "circle-arrow-out-down-left": "circle-arrow-down-left-exit",
    "circle-arrow-out-down-right": "circle-arrow-down-right-exit",
    "circle-arrow-out-up-left": "circle-arrow-up-left-exit",
    "circle-arrow-out-up-right": "circle-arrow-up-right-exit",
    "clock-alert": "clock-exclamation-point",
    "cloud-alert": "cloud-exclamation-point",
    "fold-horizontal": "arrows-to-axis-dashed-vertical",
    "fold-vertical": "arrows-to-axis-dashed-horizontal",
    "link-2": "link-horizontal",
    "link-2-off": "link-horizontal-off",
    "mail-warning": "mail-exclamation-point",
    "message-circle-warning": "message-circle-exclamation-point",
    "message-square-warning": "message-square-exclamation-point",
    "navigation-2": "navigation-vertical",
    "navigation-2-off": "navigation-vertical-off",
    "octagon-alert": "octagon-exclamation-point",
    "person-standing": "person-arms-spread",
    "search-alert": "search-exclamation-point",
    "shield-alert": "shield-exclamation-point",
    "square-arrow-out-down-left": "square-arrow-down-left-exit",
    "square-arrow-out-down-right": "square-arrow-down-right-exit",
    "square-arrow-out-up-left": "square-arrow-up-left-exit",
    "square-arrow-out-up-right": "square-arrow-up-right-exit",
    "square-split-horizontal": "square-axis-horizontal",
    "square-split-vertical": "square-axis-vertical",
    "triangle-alert": "triangle-exclamation-point",
    "triangles-centerline-dashed-horizontal": "carets-to-axis-dashed-horizontal",
    "triangles-centerline-dashed-vertical": "carets-to-axis-dashed-vertical",
    "unfold-horizontal": "arrows-from-axis-dashed-vertical",
    "unfold-vertical": "arrows-from-axis-dashed-horizontal",
    "unlink": "link-broken",
    "unlink-2": "link-horizontal-broken",
}.items():
    ICON_MARKUP[alias] = ICON_MARKUP[current]

# Dropped with no replacement; keep the last vendored drawings.
ICON_MARKUP["bold"] = '<path d="M6 12h9a4 4 0 0 1 0 8H7a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h7a4 4 0 0 1 0 8"/>'
ICON_MARKUP["heading"] = '<path d="M6 12h12"/><path d="M6 20V4"/><path d="M18 20V4"/>'
ICON_MARKUP["copyright"] = '<circle cx="12" cy="12" r="10"/><path d="M14.83 14.83a4 4 0 1 1 0-5.66"/>'
ICON_MARKUP["square-centerline-dashed-horizontal"] = (
    '<path d="M8 3H5a2 2 0 0 0-2 2v14c0 1.1.9 2 2 2h3"/>'
    '<path d="M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"/>'
    '<path d="M12 20v2"/><path d="M12 14v2"/><path d="M12 8v2"/><path d="M12 2v2"/>'
)
ICON_MARKUP["square-centerline-dashed-vertical"] = (
    '<path d="M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"/>'
    '<path d="M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"/>'
    '<path d="M4 12H2"/><path d="M10 12H8"/><path d="M16 12h-2"/><path d="M22 12h-2"/>'
)

ICON_NAMES = frozenset(ICON_MARKUP)
