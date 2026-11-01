# Source this from every script: tool paths + env. Works on Windows (Git Bash) and macOS.
if [ -n "$LOCALAPPDATA" ]; then                            # Windows: tools installed with winget
  W="$(cygpath -u "$LOCALAPPDATA" 2>/dev/null)/Microsoft/WinGet/Packages"
  for d in "$W"/Gyan.FFmpeg*/ffmpeg-*/bin "$W"/astral-sh.uv* "$W"/OpenJS.NodeJS*/node-*; do
    [ -d "$d" ] && case ":$PATH:" in *":$d:"*) ;; *) PATH="$d:$PATH" ;; esac
  done
fi
export PATH
export PYTHONUTF8=1
export HF_HUB_DISABLE_SYMLINKS=1
export VENV="$HOME/.cache/video-editor/whisperx-venv"
if [ -x "$VENV/Scripts/python.exe" ]; then export VPY="$VENV/Scripts/python.exe"; else export VPY="$VENV/bin/python"; fi   # numpy / whisperx
export RPY="$(command -v python3 || command -v python)"   # system Python: Resolve scripting (a venv python can segfault on it)
export REEL_HOME="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
