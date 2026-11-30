#!/usr/bin/env bash
set -euo pipefail
echo 'Remove only the directory created by the installer after backing up custom changes:'
echo 'Claude Code: ~/.claude/skills/aso'
echo 'Codex: ${CODEX_HOME:-~/.codex}/skills/storesift'
echo 'For plugin installation use /plugin uninstall store-sift@store-sift-marketplace.'
echo 'No files were removed.'
