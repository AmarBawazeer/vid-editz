"""Dotted world map for the mohalla pop-ups -> assets/map.json (equirectangular, Natural Earth 110m land)."""
import json, sys, numpy as np
g = json.load(open(sys.argv[1]))
polys = []
for f in g["features"]:
    geo = f["geometry"]; cs = geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]
    for p in cs: polys.append(np.array(p[0]))
def inside(x, y):
    for P in polys:
        if not (P[:,0].min() <= x <= P[:,0].max() and P[:,1].min() <= y <= P[:,1].max()): continue
        xs, ys = P[:,0], P[:,1]; xj, yj = np.roll(xs,1), np.roll(ys,1)
        if (((ys > y) != (yj > y)) & (x < (xj - xs) * (y - ys) / (yj - ys + 1e-12) + xs)).sum() % 2: return True
    return False
LON0, LON1, LAT0, LAT1 = -128, 158, -38, 62
W = 1000; H = round(W * (LAT1 - LAT0) / (LON1 - LON0)); step = 2.4
P = lambda lon, lat: [round((lon - LON0) / (LON1 - LON0) * W, 1), round((LAT1 - lat) / (LAT1 - LAT0) * H, 1)]
dots = [P(lon, lat) for lat in np.arange(LAT1, LAT0, -step) for lon in np.arange(LON0, LON1, step) if inside(lon, lat)]
cities = {"HYDERABAD": P(78.47, 17.38), "DUBAI": P(55.27, 25.2), "LONDON": P(-0.13, 51.5), "JEDDAH": P(39.2, 21.5), "HONG KONG": P(114.17, 22.3),
          "CHICAGO": P(-87.6, 41.9), "TORONTO": P(-79.4, 43.7), "SYDNEY": P(151.2, -33.87), "KUWAIT": P(47.98, 29.37)}
ask = [P(-47.9, -15.8), P(-118.2, 34.0), P(36.8, -1.3)]
json.dump({"w": W, "h": H, "dots": dots, "cities": cities, "ask": ask}, open("assets/map.json", "w"))
print(W, H, len(dots))
