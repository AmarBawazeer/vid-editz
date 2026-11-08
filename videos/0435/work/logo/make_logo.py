# Felix Only Logo + soft drop shadow (fitted to the user's 0424 render): 1080x1920 RGBA PNG, wordmark x 714-991, y 64
import numpy as np, sys
from PIL import Image, ImageFilter
out=sys.argv[1]
lg=Image.open('assets/brand/Felix Only Logo.png').convert('RGBA').crop((345,490,1657,1193))
w=278; h=round(lg.height*w/lg.width); lg=lg.resize((w,h),Image.LANCZOS)
canvas=Image.new('RGBA',(1080,1920),(0,0,0,0))
a=Image.new('L',(1080,1920),0); a.paste(lg.getchannel('A'),(714,64))
sh=np.asarray(a.filter(ImageFilter.GaussianBlur(32))).astype(float)*0.6
shadow=Image.fromarray(np.dstack([np.zeros((1920,1080,3),np.uint8),sh.clip(0,255).astype(np.uint8)]),'RGBA')
canvas=Image.alpha_composite(canvas,shadow)
top=Image.new('RGBA',(1080,1920),(0,0,0,0)); top.paste(lg,(714,64))
Image.alpha_composite(canvas,top).save(out)
print('logo',w,h)
