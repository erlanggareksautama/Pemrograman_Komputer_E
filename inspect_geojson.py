import json
from pathlib import Path
from collections import Counter
p = Path('GEOJSON2.0.geojson')
obj = json.loads(p.read_text(encoding='utf-8'))
coords = []

def collect(gs, pts):
    if isinstance(gs, list) and gs and isinstance(gs[0], list):
        for item in gs:
            collect(item, pts)
    elif isinstance(gs, list) and len(gs) == 2 and isinstance(gs[0], (int, float)):
        pts.append(tuple(gs))

for feat in obj['features']:
    grid = feat['properties'].get('gridcode')
    fid = feat['properties'].get('fid')
    pts = []
    collect(feat['geometry']['coordinates'], pts)
    if not pts:
        continue
    xs = [x for x, y in pts]
    ys = [y for x, y in pts]
    coords.append((fid, grid, sum(xs) / len(xs), sum(ys) / len(ys), len(pts)))

coords.sort(key=lambda x: (x[1], x[2], x[3]))
print('lon range', min(x[2] for x in coords), max(x[2] for x in coords))
print('lat range', min(x[3] for x in coords), max(x[3] for x in coords))
print('counts', Counter(x[1] for x in coords))
print('sample grid 4/5')
for item in coords:
    if item[1] in (4,5):
        print(item)
        break
