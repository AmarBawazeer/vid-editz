"""Make a Resolve timeline file (.drt) that holds ONE blank Adjustment Clip of an exact length.
Resolve 21.0's API cannot create or trim an Adjustment Clip, so: patch <Duration> in the exported template
(assets/brand/adjustment_clip_blank_1003f.drt = a zip of XML; the clip sits alone on V1, grade reset, 30 fps, 1080x1920),
import the result with MediaPool.ImportTimelineFromFile and build the reel ON that timeline (add tracks under it with
AddTrack("video", {"index": n})).  usage: python -X utf8 scripts/adjustment_clip_drt.py <frames> <out.drt>"""
import os, re, sys, zipfile
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "brand", "adjustment_clip_blank_1003f.drt")


def make(frames, out):
    zin = zipfile.ZipFile(SRC); zout = zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED)
    n = 0
    for i in zin.infolist():
        data = zin.read(i.filename)
        if i.filename.startswith("SeqContainer/"):
            s = data.decode("utf8")
            s, n = re.subn(r"(<Name>Adjustment Clip</Name>\s*<Start>\d+</Start>\s*<Duration>)\d+(</Duration>)", rf"\g<1>{int(frames)}\g<2>", s)
            # the template was exported from a reel that still had three English subtitle clips ("Whatever your position, ...") on an
            # "EN" subtitle track: they rode along into every timeline made from it (0554, 0562). Drop the whole subtitle track.
            s = re.sub(r"<SubtitleTrackVec>.*?</SubtitleTrackVec>", "<SubtitleTrackVec/>", s, flags=re.S)
            data = s.encode("utf8")
        zout.writestr(i, data)
    zout.close()
    assert n == 1, f"adjustment clip not found ({n})"
    return out


if __name__ == "__main__":
    print(make(int(sys.argv[1]), sys.argv[2]))
