#!/usr/bin/env python3
"""Build the Claude directory bundle from the shared ASO pack."""

from __future__ import annotations

import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "store-sift"

SHARED_DIRS = ("skills", "agents", "data", "templates", "examples")
PLUGIN_DOCS = (
    "SOURCES.md",
    "DATA_FORMATS.md",
    "COMPETITOR_RESEARCH.md",
)
PLUGIN_ASSETS = ("listing-demo.gif", "storesift-icon.png")
OMIT_SCRIPTS = {"play_vitals.py", "package_claude_plugin.py", "lint_changed_listings.py"}


def copy_tree(source: Path, destination: Path) -> None:
    for item in source.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"Refusing to package symlink: {item}")
        if not item.is_file() or "__pycache__" in item.parts or item.suffix == ".pyc":
            continue
        target = destination / item.relative_to(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)


def copy_text_with_replacements(relative: str, replacements: tuple[tuple[str, str], ...]) -> None:
    source = ROOT / relative
    text = source.read_text(encoding="utf-8")
    for old, new in replacements:
        if old not in text:
            raise ValueError(f"Expected package text not found in {relative}: {old[:80]}")
        text = text.replace(old, new)
    target = PLUGIN / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    for folder in SHARED_DIRS:
        copy_tree(ROOT / folder, PLUGIN / folder)

    (PLUGIN / "scripts").mkdir(parents=True, exist_ok=True)
    for source in (ROOT / "scripts").glob("*.py"):
        if source.name in OMIT_SCRIPTS:
            continue
        shutil.copy2(source, PLUGIN / "scripts" / source.name)

    docs = PLUGIN / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    for name in PLUGIN_DOCS:
        shutil.copy2(ROOT / "docs" / name, docs / name)
    asset_dir = PLUGIN / "assets"
    asset_dir.mkdir(parents=True, exist_ok=True)
    obsolete_icon = asset_dir / "bipin-aso-icon.png"
    if obsolete_icon.is_file():
        obsolete_icon.unlink()
    for name in PLUGIN_ASSETS:
        shutil.copy2(ROOT / "assets" / name, asset_dir / name)
    shutil.copy2(ROOT / "LICENSE", PLUGIN / "LICENSE")

    plugin_manifest_path = PLUGIN / ".claude-plugin" / "plugin.json"
    plugin_manifest = json.loads(plugin_manifest_path.read_text(encoding="utf-8"))
    plugin_manifest["documentationUrl"] = "https://github.com/BipinBudhathoki01/storesift/blob/main/plugins/store-sift/README.md"
    plugin_manifest["privacyPolicyUrl"] = "https://github.com/BipinBudhathoki01/storesift/blob/main/plugins/store-sift/PRIVACY.md"
    manifest_dir = PLUGIN / ".claude-plugin"
    manifest_dir.mkdir(parents=True, exist_ok=True)
    plugin_manifest_path.write_text(
        json.dumps(plugin_manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    copy_text_with_replacements(
        "skills/aso-vitals/SKILL.md",
        ((
            "When a user has Google Play Developer Reporting API access, they can run `scripts/play_vitals.py` for dated crash and ANR data. Treat API data as vitals only; store listing visitors, clicks, and CTR must come from a supplied Play Console export. Keep date range, timezone, dimensions, and missing data visible in the report.",
            "Use supplied Google Play vitals metrics or a Play Console export. This plugin bundle does not request Google credentials or connect to the Play Developer Reporting API. Keep date range, timezone, dimensions, and missing data visible in the report.",
        ),),
    )
    copy_text_with_replacements(
        "agents/aso-vitals.md",
        ((
            "When configured credentials are available, `scripts/play_vitals.py` can fetch actual crash and ANR metrics from Google's Play Developer Reporting API. Label API data as Android vitals; listing visitors and click-through rate come from a Play Console export, not this API.",
            "Use only supplied Google Play vitals metrics or Play Console exports. This plugin bundle does not request Google credentials or connect to the Play Developer Reporting API. Keep listing visitors and click-through rate separate from Android vitals.",
        ),),
    )
    copy_text_with_replacements(
        "skills/aso-offline/SKILL.md",
        ((
            "- Never invoke `scripts/play_vitals.py` in this mode. It calls Google's API. Supplied vitals values in a listing file can be checked locally.",
            "- Use supplied vitals values in a listing file; do not access a store account or call a remote service.",
        ),),
    )

    for filename in ("README.md", "PRIVACY.md"):
        if not (PLUGIN / filename).is_file():
            raise FileNotFoundError(f"Create {PLUGIN / filename} before packaging")

    files = sum(1 for path in PLUGIN.rglob("*") if path.is_file())
    print(f"Packaged {files} files in {PLUGIN.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
