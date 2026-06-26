#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${CURSOR_USER_SKILLS_DIR:-$HOME/.agents/skills}"
mkdir -p "$DEST"
rsync -a "$ROOT/.agents/skills/" "$DEST/"
echo "Merged .agents/skills/ from $ROOT into $DEST"
