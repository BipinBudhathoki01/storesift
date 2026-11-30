#!/usr/bin/env python3
"""Build the Claude directory bundle from the shared ASO pack."""

from __future__ import annotations

import json
from pathlib import Path
import re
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
PLUGIN_OVERLAYS = (
    "skills/aso/SKILL.md",
    "skills/aso-offline/SKILL.md",
    "skills/aso-reviews/SKILL.md",
    "skills/aso-flow/SKILL.md",
    "agents/aso-appstore.md",
    "agents/aso-competitor-lookup.md",
    "agents/aso-competitor.md",
    "agents/aso-experiments.md",
    "agents/aso-geo.md",
    "agents/aso-keywords.md",
    "agents/aso-offline-audit.md",
    "agents/aso-playstore.md",
    "agents/aso-policy.md",
    "agents/aso-reporting.md",
    "docs/DATA_FORMATS.md",
    "docs/COMPETITOR_RESEARCH.md",
    "examples/play-listing-performance.md",
    "examples/reviews.md",
    "examples/quick-demo.md",
    "templates/master-action-plan.md",
)
ALLOWED_TEXT_SUFFIXES = {".json", ".md", ".txt", ".yaml", ".yml"}
ALLOWED_IMAGE_SUFFIXES = {".gif", ".jpeg", ".jpg", ".png", ".webp"}


def copy_tree(source: Path, destination: Path) -> None:
    for item in source.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"Refusing to package symlink: {item}")
        if not item.is_file() or "__pycache__" in item.parts:
            continue
        if item.suffix.lower() not in ALLOWED_TEXT_SUFFIXES | ALLOWED_IMAGE_SUFFIXES:
            continue
        target = destination / item.relative_to(source)
        copy_file(item, target)


def copy_file(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.suffix.lower() in ALLOWED_TEXT_SUFFIXES or source.name == "LICENSE":
        destination.write_text(
            source.read_text(encoding="utf-8"),
            encoding="utf-8",
            newline="\n",
        )
    else:
        shutil.copy2(source, destination)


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


def apply_plugin_overlays() -> None:
    overlay_root = ROOT / "marketplace-content"
    for relative in PLUGIN_OVERLAYS:
        source = overlay_root / relative
        if not source.is_file():
            raise FileNotFoundError(f"Missing marketplace-safe source: {source}")
        target = PLUGIN / relative
        copy_file(source, target)


def restrict_component_tools() -> None:
    read_only_tools = ["allowed-tools:", "  - Read", "  - Grep", "  - Glob", "  - LS"]
    for path in PLUGIN.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            continue
        end = text.find("\n---", 4)
        if end < 0:
            continue
        lines = text[4:end].splitlines()
        sanitized: list[str] = []
        index = 0
        changed = False
        while index < len(lines):
            line = lines[index]
            if line.startswith("allowed-tools:"):
                sanitized.extend(read_only_tools)
                index += 1
                while index < len(lines) and (lines[index].startswith((" ", "\t")) or not lines[index]):
                    index += 1
                changed = True
                continue
            if line.startswith("tools:"):
                sanitized.append("tools: Read, Grep, Glob, LS")
                changed = True
            else:
                sanitized.append(line)
            index += 1
        if changed:
            path.write_text("---\n" + "\n".join(sanitized) + text[end:], encoding="utf-8", newline="\n")


def validate_bundle_files() -> None:
    for path in PLUGIN.rglob("*"):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix not in ALLOWED_TEXT_SUFFIXES | ALLOWED_IMAGE_SUFFIXES and path.name != "LICENSE":
            raise ValueError(f"Unsupported plugin file type: {path.relative_to(PLUGIN)}")
        payload = path.read_bytes()
        if suffix in ALLOWED_TEXT_SUFFIXES or path.name == "LICENSE":
            if b"\r" in payload:
                raise ValueError(f"Non-LF line ending in text file: {path.relative_to(PLUGIN)}")
            if b"\0" in payload:
                raise ValueError(f"NUL byte in text file: {path.relative_to(PLUGIN)}")
            text = payload.decode("utf-8")
            if text.startswith("#!"):
                raise ValueError(f"Executable shebang in plugin file: {path.relative_to(PLUGIN)}")
            if path.suffix.lower() == ".md" and ("Bash" in text or "WebFetch" in text or "WebSearch" in text):
                frontmatter = text.split("---", 2)[1] if text.startswith("---\n") else ""
                if re.search(r"(?m)^(?:allowed-tools|allowedTools|tools):.*\b(?:Bash|WebFetch|WebSearch|Task)\b", frontmatter):
                    raise ValueError(f"Restricted tool in component metadata: {path.relative_to(PLUGIN)}")


def main() -> int:
    shutil.rmtree(PLUGIN / "scripts", ignore_errors=True)
    for folder in SHARED_DIRS:
        copy_tree(ROOT / folder, PLUGIN / folder)
    for csv_file in PLUGIN.rglob("*.csv"):
        csv_file.unlink()

    docs = PLUGIN / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    for name in PLUGIN_DOCS:
        copy_file(ROOT / "docs" / name, docs / name)
    asset_dir = PLUGIN / "assets"
    asset_dir.mkdir(parents=True, exist_ok=True)
    obsolete_icon = asset_dir / "bipin-aso-icon.png"
    if obsolete_icon.is_file():
        obsolete_icon.unlink()
    for name in PLUGIN_ASSETS:
        copy_file(ROOT / "assets" / name, asset_dir / name)
    copy_file(ROOT / "LICENSE", PLUGIN / "LICENSE")
    apply_plugin_overlays()
    restrict_component_tools()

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
    for filename in ("README.md", "PRIVACY.md"):
        if not (PLUGIN / filename).is_file():
            raise FileNotFoundError(f"Create {PLUGIN / filename} before packaging")

    validate_bundle_files()

    files = sum(1 for path in PLUGIN.rglob("*") if path.is_file())
    print(f"Packaged {files} files in {PLUGIN.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
