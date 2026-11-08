# Fit the drop shadow of the user's 0424 logo (thosewhoknow.mp4 @12 s) : blurred alpha, offset dy, opacity o
import numpy as np, sys
from PIL import Image, ImageFilter
S=sys.argv[1]
fr=np.asarray(Image.open(f'{S}/twk_12.png').convert('RGB')).astype(float).mean(2)
lg=Image.open('assets/brand/Felix Only Logo.png').convert('RGBA').crop((345,490,1657,1193))
w=278; h=round(lg.height*w/lg.width); lg=lg.resize((w,h),Image.LANCZOS)
A=np.zeros((1920,1080)); x0,y0=714,64
A[y0:y0+h,x0:x0+w]=np.asarray(lg)[...,3]/255.
# measured background: sample far sky, fit a vertical linear gradient from columns far from logo
xs=list(range(580,640)); bg_col=fr[:, xs].mean(1)
m=A>0.02
ring=np.zeros_like(A,bool); ring[30:300,680:1030]=True; ring&=~(np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)))>0)
best=None
for sig in [26,32,38,44,52,60]:
  B=np.asarray(Image.fromarray((A*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(sig)))/255.
  for dy in [0,4,8,14,20]:
    Bs=np.roll(B,dy,0)
    for o in np.arange(0.2,0.95,0.05):
      pred=bg_col[:,None]*(1-o*Bs)
      err=np.mean((pred[ring]-fr[ring])**2)
      if best is None or err<best[0]: best=(err,sig,dy,round(o,2))
print('best err,sigma,dy,opacity',best)
