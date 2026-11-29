"""Download the chosen photos from the family blog into images/<name>.jpg (max 1600 px wide).

Run from the repo root:  python3 tools/photos.py
PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
photos in the order they appear in the post). To swap a photo, change its pair, move the old JPEG to the Trash, and rerun.
python3 here has no HTTPS certificates set up, so this fetches through curl.
"""
import io
import json
import pathlib
import re
import subprocess

from PIL import Image, ImageOps

here = pathlib.Path(__file__).resolve().parent.parent
posts = json.loads((here / "data" / "blog-posts.json").read_text())

PICKS = {
    # Day 1 Fly to Los Cabos
    "plane": (0, 4), "bcs": (0, 7), "sanjose": (0, 12), "sunsetbeach": (0, 22), "nightview": (0, 25),
    # Day 2 Christmas Eve, Chileno Beach, taco tour
    "chileno": (0, 38), "snorkel": (0, 42), "buried": (0, 44), "fireworks": (0, 63), "tacostreet": (0, 74),
    # Day 3 Christmas in Cabo
    "tree": (0, 80), "bubbles": (0, 88), "santa": (0, 90), "family": (0, 99), "landsend": (0, 114), "cover": (0, 122),
    "marina": (0, 129),
    # Day 4 North to La Paz
    "townview": (0, 130), "church": (0, 134), "zack": (0, 135), "sleep": (0, 136), "icecream": (1, 1),
    # Day 5 El Caimancito and the malecon
    "caimancito": (1, 11), "sandcastle": (1, 16), "lapazsign": (1, 25), "pearl": (1, 26), "sunsetsisters": (1, 29),
   
    # Day 6 Church in Spanish
    "church2": (1, 43), "beachwalk": (1, 45), "shells": (1, 49), "sundaydinner": (1, 51),
    # Day 7 Balandra and the catamaran
    "sunrise": (1, 55), "shallow": (1, 62), "balandra": (1, 70), "catamaran": (1, 79), "nets": (1, 88), "wheel": (1, 97),
    "boatgroup": (1, 103),
    # Day 8 Home
    "airport": (1, 112),
}

credits = []
for name, (pi, ii) in PICKS.items():
    post = posts[pi]
    url = re.sub(r"/(s\d+(-h)?|w\d+-h\d+)/", "/s1600/", post["images"][ii])
    out = here / "images" / f"{name}.jpg"
    credits.append({"name": name, "post": post["title"], "url": post["url"]})
    if out.exists():
        continue
    raw = subprocess.run(["curl", "-s", "-f", "-L", url], capture_output=True, check=True).stdout
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
    im.thumbnail((1600, 1600))
    im.save(out, quality=78, optimize=True, progressive=True)
    print(name, im.size, f"{out.stat().st_size // 1024} KB")
(here / "images" / "credits.json").write_text(json.dumps(credits, indent=1))
