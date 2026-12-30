# Tools

## Setup (Mac or Linux)
    bash tools/setup.sh

## Setup (Windows, in PowerShell)
    winget install Gyan.FFmpeg OpenJS.NodeJS.LTS Python.Python.3.12
    # close and reopen PowerShell
    py -m venv .venv
    .venv\Scripts\pip install -U "yt-dlp[default]" openai-whisper
    npm install -g hyperframes
    mkdir projects\remotion-app; cd projects\remotion-app
    npm init -y; npm install remotion @remotion/cli react react-dom

## Music and sound effects
    python3 tools/find_audio.py sfx "rain"
    python3 tools/find_audio.py music "calm piano"
Files go to assets/sfx or assets/music, with credits in CREDITS.md. Check the licence and add the credit in your video description when it asks for it.

## Downloads
Use yt-dlp only for your own videos or ones you have permission to use.

## Test status (30 Dec 2026, Claude's temporary Linux computer)
| Tool | Result |
|---|---|
| FFmpeg 6.1.1 | Working: made a 1080x1920 test video |
| Remotion 4.0.552 | Working: rendered a test video |
| Hyperframes 0.10.82 | Working: rendered a test video |
| yt-dlp 2026.12.12 | Installed; download not tested (YouTube unreachable) |
| Whisper 20250625 | Installed; transcription not tested (model download unreachable) |
| Openverse search | Script written; not tested (site unreachable) |
