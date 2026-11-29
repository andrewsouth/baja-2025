"""Fetch the road routes (the rental van) from the public OSRM router into route.json.

Run from this folder:  python3 route.py
Points are (lat, lon).
"""
import json
import subprocess
import time

P = {
    "sjd": (23.1518, -109.7215), "sanjose": (23.0618, -109.6975), "resort": (22.8792, -109.9058), "chileno": (22.9506, -109.8063),
    "lapaz": (24.1625, -110.3128), "caimancito": (24.2045, -110.3005), "balandra": (24.3215, -110.3240),
}
# key: (stops in order, label)
SEG = {
    "d1": (["sjd", "sanjose", "sjd", "resort"], "Day 1: the airport, San José del Cabo, and the resort"),
    "d2": (["resort", "chileno", "resort"], "Day 2: Chileno Beach"),
    "d4": (["resort", "sjd", "lapaz"], "Day 4: Cabo San Lucas to the airport and La Paz"),
    "d5": (["lapaz", "caimancito", "lapaz"], "Day 5: El Caimancito"),
    "d7": (["lapaz", "balandra", "lapaz"], "Day 7: Balandra"),
    "d8": (["lapaz", "sjd"], "Day 8: La Paz to the airport"),
}
out = {}
for k, (seq, label) in SEG.items():
    co = ";".join(f"{P[s][1]},{P[s][0]}" for s in seq)
    url = f"https://router.project-osrm.org/route/v1/driving/{co}?overview=full&geometries=geojson"
    d = json.loads(subprocess.run(["curl", "-s", "-A", "trip-map-builder/1.0", url], capture_output=True, text=True, timeout=90).stdout)
    r = d["routes"][0]
    out[k] = {"label": label, "coords": [[round(x, 5), round(y, 5)] for x, y in r["geometry"]["coordinates"]],
              "km": round(r["distance"] / 1000), "hours": round(r["duration"] / 3600, 1),
              "legs": [round(l["distance"] / 1000) for l in r["legs"]]}
    print(k, out[k]["km"], "km", out[k]["hours"], "h", out[k]["legs"])
    time.sleep(1.2)
json.dump({"points": P, "routes": out}, open("route.json", "w"))
