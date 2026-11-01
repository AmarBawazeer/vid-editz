"""Create (or refresh) a reel project folder from this skill, then check the machine.
python setup_project.py <project folder>        copies the toolkit, kit and cover template, writes brand.json if missing
python setup_project.py <project folder> --check   only checks tools and brand.json
Re-running refreshes scripts/, videos/_kit, _cover and _template; reels, brand.json and assets/brand are never touched."""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = {
    "name": "CLIENT NAME",
    "presenter": "SPEAKER NAME",
    "presenter_title": "THEIR TITLE",
    "phone": "",
    "logo_for_light_footage": "assets/brand/logo_dark_text.png",
    "logo_for_dark_footage": "assets/brand/logo_light_text.png",
    "end_card": "assets/brand/end_card.mp4",
    "no_go": [],
}


def install(root):
    v = os.path.join(root, "videos")
    os.makedirs(v, exist_ok=True)
    for sub in ("assets/brand", "assets/stock/video", "assets/stock/music", "assets/stock/sfx", "assets/stock/images"):
        os.makedirs(os.path.join(root, sub), exist_ok=True)
    for src, dst in (("toolkit", "scripts"), ("assets/kit", "videos/_kit"), ("assets/cover", "videos/_cover"), ("assets/template", "videos/_template")):
        d = os.path.join(root, dst)
        if os.path.isdir(d):
            shutil.rmtree(d)
        shutil.copytree(os.path.join(HERE, src), d)
    shutil.copy(os.path.join(HERE, "assets", "reels_safe_zone_1080x1920.png"), os.path.join(root, "assets"))
    log = os.path.join(root, "assets", "stock", "SOURCES.tsv")
    if not os.path.exists(log):
        open(log, "w", encoding="utf-8").write("file\tsource\turl\tnotes\n")
    b = os.path.join(root, "brand.json")
    if not os.path.exists(b):
        json.dump(BRAND, open(b, "w", encoding="utf-8"), indent=2)
        print("wrote brand.json: fill it in (references/brand-setup.md)")
    print("project ready:", root)


def ver(cmd):
    exe = shutil.which(cmd[0])
    if not exe:
        return None
    try:
        return subprocess.run([exe, *cmd[1:]], capture_output=True, text=True, timeout=30).stdout.splitlines()[0]
    except Exception as e:
        return f"found, but it failed: {e}"


def check(root):
    bad = 0

    def line(ok, what, fix=""):
        nonlocal bad
        bad += 0 if ok else 1
        print(("ok      " if ok else "MISSING ") + what + ("" if ok or not fix else f"   -> {fix}"))

    win = sys.platform == "win32"
    ff = ver(["ffmpeg", "-version"])
    m = re.search(r"version n?(\d+)", ff or "")
    line(bool(m) and int(m.group(1)) >= 7, f"ffmpeg 7+ ({ff})", "winget install Gyan.FFmpeg" if win else "brew install ffmpeg")
    line(bool(ver(["node", "--version"])), f"node ({ver(['node', '--version'])})", "winget install OpenJS.NodeJS.LTS" if win else "brew install node")
    line(sys.version_info[:2] >= (3, 10), f"python {sys.version.split()[0]}")
    line(bool(ver(["uv", "--version"])), "uv (makes the transcription venv)", "winget install astral-sh.uv" if win else "brew install uv")
    venv = os.path.expanduser("~/.cache/video-editor/whisperx-venv")
    line(os.path.isdir(venv), "transcription venv", "see references/setup.md")
    mods = [os.environ.get("RESOLVE_SCRIPT_API", ""), r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting",
            "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting", "/opt/resolve/Developer/Scripting"]
    line(any(p and os.path.isdir(p) for p in mods), "DaVinci Resolve scripting folder", "install DaVinci Resolve Studio")
    b = os.path.join(root, "brand.json")
    if os.path.exists(b):
        c = json.load(open(b, encoding="utf-8"))
        line(c.get("name") != BRAND["name"], "brand.json filled in", "fill name, presenter, logos, end card")
        for k in ("logo_for_light_footage", "logo_for_dark_footage", "end_card"):
            if c.get(k):                                # null = this client has none
                line(os.path.exists(os.path.join(root, c[k])), f"brand file {k}: {c[k]}", "put the file in assets/brand or fix the path")
    else:
        line(False, "brand.json", "run setup_project.py <folder>")
    print("all good" if not bad else f"{bad} item(s) to fix")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = os.path.abspath(sys.argv[1])
    if "--check" not in sys.argv:
        install(root)
    check(root)
