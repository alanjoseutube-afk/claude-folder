#!/usr/bin/env bash
# Installs only what is missing. For Mac or Linux. Run: bash tools/setup.sh
set -e
cd "$(dirname "$0")/.."
has() { command -v "$1" >/dev/null 2>&1; }
pkg() { if has brew; then brew install "$@"; else sudo apt-get update && sudo apt-get install -y "$@"; fi; }
has ffmpeg || pkg ffmpeg
has node && [ "$(node -p 'process.versions.node.split(".")[0]')" -ge 22 ] || { echo "Install Node.js 22+ from https://nodejs.org, then run again."; exit 1; }
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -U "yt-dlp[default]" pillow numpy
.venv/bin/python -c "import whisper" 2>/dev/null || .venv/bin/pip install -U openai-whisper
has hyperframes || npm install -g hyperframes
[ -d projects/remotion-app/node_modules ] || (mkdir -p projects/remotion-app && cd projects/remotion-app && { [ -f package.json ] || npm init -y; } && npm install remotion @remotion/cli react react-dom)
echo "--- check ---"
ffmpeg -version | head -1
.venv/bin/yt-dlp --version
.venv/bin/python -c "import whisper; print('whisper', whisper.__version__)"
hyperframes --version
(cd projects/remotion-app && npx remotion versions | head -3)
