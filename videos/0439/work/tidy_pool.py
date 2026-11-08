"""Remove superseded 0439 renders from the '0439 build' bin (only exact names listed; current versions stay)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts"))
from resolve_api import connect, bin_
r, p, mp = connect("chabutramission")
OLD = {f"{c}_v{v}.mov" for c in ("c1_chase_lathi", "c2_held_on_road", "c3_group_steps") for v in (1, 2)} | \
      {"popups_v1.mov", "popups_v2.mov", "r0439_sfx_transitions_v2.wav", "r0439_sfx_graphics_v2.wav", "r0439_sfx_graphics_v3.wav"}
b = bin_(mp, "0439 build")
dead = [c for c in b.GetClipList() if c.GetName() in OLD]
print("removing", sorted(c.GetName() for c in dead))
if dead: mp.DeleteClips(dead)
print("left", sorted(c.GetName() for c in b.GetClipList()))
