#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera il tracciato SVG della Sardegna usato come filigrana nella schermata
di accesso, a partire dai dati costieri reali.

Fonte: Natural Earth 1:10m "land" — dominio pubblico, nessuna attribuzione
richiesta (https://www.naturalearthdata.com/about/terms-of-use/).

Il poligono dell'isola viene isolato per riquadro geografico, semplificato con
Ramer-Douglas-Peucker e proiettato in coordinate SVG correggendo la longitudine
per il coseno della latitudine media, così le proporzioni restano quelle vere
(l'isola è alta circa il doppio della sua larghezza).

Uso:
    python3 tools/build_sardegna.py            # stampa viewBox e path
    python3 tools/build_sardegna.py --check    # scrive anche un'anteprima HTML
"""

import json
import math
import os
import sys
import urllib.request

SRC = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_land.geojson"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache", "ne_10m_land.geojson")

# riquadro che contiene la sola Sardegna (esclude Corsica e isole minori)
BBOX = (8.0, 10.0, 38.7, 41.4)
EPSILON = 0.008      # ~800 m: conserva golfi e capi, scarta il rumore costiero
WIDTH = 200.0


def load_land():
    if not os.path.exists(CACHE):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        print("scarico Natural Earth (~10 MB)…", file=sys.stderr)
        urllib.request.urlretrieve(SRC, CACHE)
    return json.load(open(CACHE, encoding="utf-8"))


def sardinia_ring(geojson):
    lo0, lo1, la0, la1 = BBOX
    best = None
    for feat in geojson["features"]:
        geom = feat["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for poly in polys:
            ring = poly[0]
            lons = [c[0] for c in ring]
            lats = [c[1] for c in ring]
            if lo0 < min(lons) and max(lons) < lo1 and la0 < min(lats) and max(lats) < la1:
                area = (max(lons) - min(lons)) * (max(lats) - min(lats))
                if best is None or area > best[0]:
                    best = (area, ring)
    if best is None:
        sys.exit("Sardegna non trovata nel riquadro indicato.")
    return best[1]


def rdp(pts, eps):
    """Ramer-Douglas-Peucker iterativo (la ricorsione sfonda il limite di Python)."""
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        ax, ay = pts[i]
        bx, by = pts[j]
        dx, dy = bx - ax, by - ay
        den = dx * dx + dy * dy
        dmax, idx = 0.0, i
        for k in range(i + 1, j):
            px, py = pts[k]
            if den == 0:
                d = math.hypot(px - ax, py - ay)
            else:
                t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / den))
                d = math.hypot(px - (ax + t * dx), py - (ay + t * dy))
            if d > dmax:
                dmax, idx = d, k
        if dmax > eps:
            keep[idx] = True
            stack.append((i, idx))
            stack.append((idx, j))
    return [p for p, k in zip(pts, keep) if k]


def to_svg(ring):
    simp = rdp(ring, EPSILON)
    lat0 = sum(p[1] for p in simp) / len(simp)
    k = math.cos(math.radians(lat0))
    xs = [p[0] * k for p in simp]
    ys = [-p[1] for p in simp]          # y cresce verso il basso in SVG
    x0, x1 = min(xs), max(xs)
    y0, y1 = min(ys), max(ys)
    height = WIDTH * (y1 - y0) / (x1 - x0)
    pts = [((x - x0) / (x1 - x0) * WIDTH, (y - y0) / (y1 - y0) * height) for x, y in zip(xs, ys)]
    d = "M" + " L".join("%.1f %.1f" % p for p in pts) + " Z"
    return len(simp), 'viewBox="0 0 %.0f %.0f"' % (WIDTH, height), d


if __name__ == "__main__":
    n, viewbox, path = to_svg(sardinia_ring(load_land()))
    print("punti: %d  |  %s  |  path: %d caratteri" % (n, viewbox, len(path)), file=sys.stderr)
    print(viewbox)
    print(path)
    if "--check" in sys.argv:
        out = os.path.join(os.path.dirname(CACHE), "sardegna_preview.html")
        open(out, "w", encoding="utf-8").write(
            '<!doctype html><meta charset=utf-8><body style="margin:0;background:#F5F0E8;'
            'display:flex;gap:50px;align-items:center;justify-content:center;height:100vh">'
            '<svg %s style="height:380px"><path d="%s" fill="#C45C48"/></svg>'
            '<svg %s style="height:380px"><path d="%s" fill="none" stroke="#1A1A2E" stroke-width="2"/></svg>'
            "</body>" % (viewbox, path, viewbox, path)
        )
        print("anteprima: " + out, file=sys.stderr)
