# AI Video Editing Workspace

## About me
- Beginner, trying AI animation video creation for the first time.
- Making YouTube Shorts.
- ElevenLabs is connected for voice-overs.
- Explain things in simple words, one step at a time.

## Where files live
| Folder | What is inside |
|---|---|
| `raw-videos/` | Original, unedited footage |
| `references/` | Scripts, notes and style examples to follow |
| `inspirations/` | Videos and ideas I like (links and notes) |
| `brand-kit/` | Logo, colours, fonts and channel style |
| `assets/music/` | Background music |
| `assets/sfx/` | Sound effects |
| `assets/images/` | Pictures, characters, backgrounds |
| `assets/fonts/` | Font files |
| `skills/` | Reusable instructions for Claude |
| `.claude/skills/` | Installed skills, such as `watch` |
| `tools/` | Setup and audio search scripts |
| `projects/` | One sub-folder per video |
| `exports/` | Finished videos |

## Skills
- `watch` (`.claude/skills/watch/SKILL.md`): use it to learn the editing style of a video I give you.
- Before running it after `tools/setup.sh`, activate the tools: `source .venv/bin/activate`.
- Do not upload downloaded videos, frames or audio from other creators to this repo.

## How I like my videos edited
These are starting defaults. Change them as I learn what I like.
- Format: vertical 9:16, 1080x1920, MP4.
- Length: about 30 seconds.
- Style: warm 2D animation.
- Captions: on, large, easy to read on a phone.
- Start with a strong hook in the first 2 seconds.
- Music stays quieter than the voice.
- Language: not decided yet. Ask me.

## Working rules
- Name each project `projects/YYYY-MM-DD-short-title/`.
- Keep the script, voice-over and notes inside the project folder.
- Put the final video in `exports/`.
- Ask before spending ElevenLabs credits.
- Never overwrite or delete original footage.
- This repo is public: never save passwords, API keys or private information.
