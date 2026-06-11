#!/usr/bin/env bash
# Install the Dailybot Brand Image Skill so Cursor auto-discovers it.
# Copies this skill into ~/.cursor/skills/dailybot-brand-images and sets up the
# Python venv used by editor/composite-logo.py.
set -euo pipefail

SKILL_NAME="dailybot-brand-images"
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${HOME}/.cursor/skills/${SKILL_NAME}"

echo "Installing '${SKILL_NAME}' -> ${DEST}"
mkdir -p "${HOME}/.cursor/skills"

if [ "${SRC}" != "${DEST}" ]; then
  rm -rf "${DEST}"
  # Copy everything except VCS metadata and any local venv.
  mkdir -p "${DEST}"
  (cd "${SRC}" && find . -path ./.git -prune -o -path ./.venv -prune -o -type f -print \
    | while read -r f; do
        mkdir -p "${DEST}/$(dirname "$f")"
        cp "$f" "${DEST}/$f"
      done)
fi

echo "Setting up Python venv for the logo helper..."
python3 -m venv "${DEST}/.venv"
"${DEST}/.venv/bin/pip" install --quiet -r "${DEST}/requirements.txt"

echo "Done. Restart Cursor (or reload) and ask your agent for a Dailybot image."
