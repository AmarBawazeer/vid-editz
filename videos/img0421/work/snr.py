import numpy as np, subprocess, sys
def env(p):
    x=subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a=np.frombuffer(x,np.int16).astype(np.float32)/32768; f=a[:len(a)//160*160].reshape(-1,160)
    return 20*np.log10(np.sqrt((f**2).mean(1))+1e-9)
r=env('videos/img0421/work/raw48k.wav')
for p in sys.argv[1:]:
    c=env(p); n=min(len(r),len(c)); rr,c=r[:n],c[:n]
    pause=(rr<-62)&(rr>-95); speech=rr>-48
    print(p.split('/')[-1], "noise %.1f speech %.1f SNR %.1f"%(np.median(c[pause]),np.median(c[speech]),np.median(c[speech])-np.median(c[pause])))
