"""Swap an SFX bed on 0439 Edit: swap_sfx.py "<track name>" <file in audio/>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, Timeline
r, p, mp = connect("chabutramission")
B = bin_(mp, "0439 build")
T = Timeline(p, mp, "0439 Edit")
item = media(mp, os.path.join(REEL, "audio", sys.argv[2]), B)
ta = T.track("audio", sys.argv[1])            # clears that track only
T.put(item, 0, 958, ta, 0, mtype=2)
mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
