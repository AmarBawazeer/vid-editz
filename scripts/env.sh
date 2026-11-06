# Source this from every script: tool paths + Windows env.
W="$HOME/AppData/Local/Microsoft/WinGet/Packages"
export PATH="$W/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin:$W/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH"
export PYTHONUTF8=1
export HF_HUB_DISABLE_SYMLINKS=1
export VENV="$HOME/.cache/video-editor/whisperx-venv"
export VPY="$VENV/Scripts/python.exe"

# HyperFrames skills (installed 2026-11-05): no usage telemetry
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1
