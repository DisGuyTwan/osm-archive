#!/usr/bin/env python3
"""Looks a few well-known lakes up in a built archive: check.py FILE. Exits 1 if one is missing, or the file nears a release's 2 GB limit."""
import gzip
import json
import os
import struct
import sys

LAKES = {"Lac aux Castors, Montréal": (45.4987, -73.5985), "Lac Saint-Jean": (48.6, -72.05), "Lac Memphrémagog": (45.1, -72.27), "Lake Simcoe": (44.42, -79.4), "High Park, Toronto": (43.639, -79.4605)}
LIMIT = 1.8e9

path = sys.argv[1]
ok = os.path.getsize(path) < LIMIT
print(f"{os.path.getsize(path) / 1e6:.0f} MB of {LIMIT / 1e6:.0f}")
with open(path, "rb") as f:
    size = struct.unpack("<8sII", f.read(16))[1]
    header = json.loads(gzip.decompress(f.read(size)))

    def part(offset, length):
        f.seek(16 + size + offset)
        return json.loads(gzip.decompress(f.read(length)))

    for name, (lat, lon) in LAKES.items():
        iy, ix = int((lat + 90) / 0.01 + 1e-9), int((lon + 180) / 0.01 + 1e-9)
        block = header["blocks"].get(f"f/{iy // 100}/{ix // 100}")
        tile = part(*block).get(f"{iy},{ix}") if block else None
        water = [r for r in part(header["indexBytes"] + tile[0], tile[1]) if r[2].get("natural") == "water"] if tile else []
        print(f"{name}: {len(water)} in the tile, {tile[1] if tile else 0} bytes")
        ok = ok and len(water) > 0
sys.exit(0 if ok else 1)
