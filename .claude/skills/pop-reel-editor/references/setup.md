# Machine setup

Run `python <skill>/setup_project.py <project folder> --check` to see what is missing. The pipeline was built and used on Windows 11 with Git Bash; macOS paths are included but have not been tested.

## Tools
| Tool | Windows | macOS |
|---|---|---|
| DaVinci Resolve **Studio** (external scripting isn't in the free version) | blackmagicdesign.com | same |
| ffmpeg 7 or newer | `winget install Gyan.FFmpeg` | `brew install ffmpeg` |
| Node.js LTS | `winget install OpenJS.NodeJS.LTS` | `brew install node` |
| uv | `winget install astral-sh.uv` | `brew install uv` |
| Python 3.12 | python.org | `brew install python@3.12` |
| Git Bash (Windows only) | `winget install Git.Git` | not needed |

In Resolve: **Preferences > System > General > External scripting using = Local**, then restart it. Resolve must be open on the right project when scripts run. The user installs these; ask before installing anything.

## Transcription venv
```bash
uv venv --python 3.12 ~/.cache/video-editor/whisperx-venv
uv pip install --python ~/.cache/video-editor/whisperx-venv/Scripts/python.exe whisperx==3.8.6 pillow numpy
```
On macOS the python is at `.../whisperx-venv/bin/python`. The first transcription downloads the large-v3 model (about 3 GB). It runs on CPU, and takes a few minutes per minute of speech.

Windows may fail that download with WinError 1314 (no symlink privilege). Turn on Developer Mode, or point `WHISPER_MODEL` at a folder holding the model.

## HyperFrames
Nothing to install: `npx --yes hyperframes@0.8.160` fetches it, and the first render downloads a browser. Keep the version pin so reels re-render identically. `remove-background` downloads its segmentation model on first use.

## Keep the shell happy
- Never name a script after a Python standard-library module.
- Use `python -X utf8`, or Devanagari and ₹ break on Windows.
- Very long folder paths break ffmpeg on Windows. Keep the project folder short.
