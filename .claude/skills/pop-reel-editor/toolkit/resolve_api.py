"""Shared Resolve-scripting helpers (system Python 3.12: a venv python can segfault on import).
Clips and tracks are always found by NAME, never by index: the user rearranges tracks between turns."""
import os, sys
for _m in (os.environ.get("RESOLVE_SCRIPT_API", "") and os.path.join(os.environ["RESOLVE_SCRIPT_API"], "Modules"),
           r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules",
           "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules",
           "/opt/resolve/Developer/Scripting/Modules"):
    if _m and os.path.isdir(_m):
        sys.path.append(_m)
import DaVinciResolveScript as d


def connect(project=None):
    r = d.scriptapp("Resolve")
    if r is None:
        sys.exit("Resolve is not running (or external scripting is off: Preferences > System > General > Local)")
    p = r.GetProjectManager().GetCurrentProject()
    if project and p.GetName() != project:
        sys.exit(f'open project "{project}" in Resolve first (current: "{p.GetName()}")')
    return r, p, p.GetMediaPool()


def timelines(p):
    return {p.GetTimelineByIndex(i).GetName(): p.GetTimelineByIndex(i) for i in range(1, p.GetTimelineCount() + 1)}


def bin_(mp, name):
    root = mp.GetRootFolder()
    return next((f for f in root.GetSubFolderList() if f.GetName() == name), None) or mp.AddSubFolder(root, name)


def media(mp, path, b):
    """The media-pool item for `path` in bin `b`, importing it once."""
    mp.SetCurrentFolder(b)
    key = path.replace("\\", "/").lower()
    hit = next((c for c in (b.GetClipList() or []) if c.GetClipProperty("File Path").replace("\\", "/").lower() == key), None)
    if hit:
        return hit
    got = mp.ImportMedia([path])
    if not got:
        sys.exit(f"Resolve could not import {path}")
    return got[0]


class Timeline:
    def __init__(self, p, mp, name, source=None):
        self.p, self.mp = p, mp
        tls = timelines(p)
        tl = tls.get(name)
        if tl is None:
            if source not in tls:
                sys.exit(f'no timeline "{name}" and no source timeline "{source}" to duplicate')
            p.SetCurrentTimeline(tls[source])
            tl = tls[source].DuplicateTimeline(name)
        p.SetCurrentTimeline(tl)
        self.tl, self.t0, self.cleared = tl, tl.GetStartFrame(), set()

    def track(self, kind, name):
        """Index of the track called `name` (created on top if missing); its clips are deleted the first time it's
        asked for in this run, so a re-run replaces instead of stacking."""
        tl = self.tl
        names = {tl.GetTrackName(kind, i): i for i in range(1, tl.GetTrackCount(kind) + 1)}
        if name in names:
            ti = names[name]
        else:
            tl.AddTrack(kind, "stereo") if kind == "audio" else tl.AddTrack(kind)
            ti = tl.GetTrackCount(kind)
            tl.SetTrackName(kind, ti, name)
        if (kind, name) not in self.cleared:
            old = tl.GetItemListInTrack(kind, ti) or []
            if old:
                tl.DeleteClips(old, False)
            self.cleared.add((kind, name))
        return ti

    def put(self, item, start, n, ti, rec, mtype=1):
        """Place source frames [start, start+n) at timeline frame `rec` (endFrame is exclusive). mtype 1 video, 2 audio."""
        return self.mp.AppendToTimeline([{"mediaPoolItem": item, "startFrame": start, "endFrame": start + n,
                                          "trackIndex": ti, "recordFrame": self.t0 + rec, "mediaType": mtype}])

    def dump(self):
        tl, t0 = self.tl, self.t0
        for kind in ("video", "audio"):
            for i in range(1, tl.GetTrackCount(kind) + 1):
                print(kind, i, tl.GetTrackName(kind, i), [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0) for x in tl.GetItemListInTrack(kind, i) or []])
        print("timeline end", tl.GetEndFrame() - t0)
