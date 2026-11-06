"""pv.py <out.png> <gid>@<rel_t> ... : headless-Chrome preview of pop-up compositions seeked to rel_t, stacked bottom to top."""
import os, subprocess, sys
sys.path.insert(0, 'videos/img0359/work')
import step3_popups as S
from PIL import Image
chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
fns = {fn()[0]: fn for fn in S.ALL}
out = sys.argv[1]; cv = Image.new('RGBA', (1080, 1920), (40, 40, 40, 255))
os.makedirs('videos/img0359/work/pv', exist_ok=True)
for arg in sys.argv[2:]:
    gid, t = arg.split('@'); _, html, _ = fns[gid]()
    html = html.replace('.clip {{ position: absolute; inset: 0; visibility: hidden; }}'.replace('{{', '{').replace('}}', '}'), '.clip { position: absolute; inset: 0; }')
    html = html.replace('</body>', f'<script>window.__timelines.main.seek({t});</script></body>')
    pv = os.path.abspath(f'videos/img0359/work/pv/{gid}.html'); open(pv, 'w', encoding='utf-8').write(html)
    png = pv[:-5] + '.png'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=1080,1920',
                    '--default-background-color=00000000', '--virtual-time-budget=5000', '--screenshot=' + png, __import__('pathlib').Path(pv).as_uri()], check=True, capture_output=True)
    cv.alpha_composite(Image.open(png).convert('RGBA'))
from PIL import ImageDraw
d = ImageDraw.Draw(cv); d.ellipse((40, 1215, 440, 1615), outline=(255, 210, 31, 255), width=9)
cv.convert('RGB').resize((540, 960)).save(out); print(out)
