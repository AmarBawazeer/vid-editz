"""Usage: python work/retime.py  -> copies each AT entry's t/end into its <section id="pN"> data-start/data-duration (run after editing AT)."""
import re, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "index.html"
s = p.read_text(encoding="utf8")
for k, t, end in re.findall(r'(p\d):\s*\{\s*t:\s*([\d.]+)[^}]*?end:\s*([\d.]+)', s):
    s = re.sub(rf'<section id="{k}" class="clip"( data-start="[^"]*" data-duration="[^"]*")?', f'<section id="{k}" class="clip" data-start="{t}" data-duration="{end}"', s)
p.write_text(s, encoding="utf8")
print("synced", re.findall(r'<section id="(p\d)" class="clip" data-start="([^"]*)" data-duration="([^"]*)"', s))
