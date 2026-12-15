#!/usr/bin/env python3
"""Maakt routes.json (route_id -> lijnnummer) uit de statische GTFS van openOV.
Gebruik: python make_routes.py          (zet routes.json naast bussen-brabant.html)
"""
import csv, io, json, urllib.request, zipfile

URL = "https://gtfs.openov.nl/gtfs/gtfs-openov-nl.zip"
req = urllib.request.Request(URL, headers={"User-Agent": "bussen-brabant/1.0"})
with urllib.request.urlopen(req, timeout=120) as r:
    z = zipfile.ZipFile(io.BytesIO(r.read()))
out = {}
with z.open("routes.txt") as f:
    for row in csv.DictReader(io.TextIOWrapper(f, "utf-8-sig")):
        if row.get("route_short_name"):
            out[row["route_id"]] = row["route_short_name"]
json.dump(out, open("routes.json", "w"), separators=(",", ":"))
print(len(out), "routes opgeslagen in routes.json")
