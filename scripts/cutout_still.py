"""Cut a person out of one still with rembg (BiRefNet portrait, good on hair): cutout_still.py <in.png> <out.png> [model]
Runs in ~/.cache/video-editor/rembg-venv. Lumen's cut_out_subject keys out light-blue clothes against wood, so covers use this."""
import sys
from PIL import Image
from rembg import new_session, remove
src, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "birefnet-portrait"
img = Image.open(src).convert("RGB")
remove(img, session=new_session(model), post_process_mask=True).save(out)
print("saved", out)
