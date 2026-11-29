"""Settings for the Christmas in Baja 2025 site, built with trip-kit (../travel/trip-kit).

Everything here is about this trip; the code that builds the pages, photos, and maps is shared in trip-kit.
Run from this folder:  python3 build.py   (see build.py for the other steps).
"""

# ---- Site
SITE = "https://andrewsouth.github.io/baja-2025/"
DESC = "The South family's Christmas in Baja California Sur, December 2025: Cabo San Lucas, Chileno Beach, La Paz, Balandra, and a catamaran on the Bay of La Paz."
BRAND = "Christmas in Baja 2025"
OG_IMAGE = "cover.jpg"      # social-preview photo, in images/

PAGES = [("index.html", "Tour"), ("cabo.html", "Los Cabos"), ("lapaz.html", "La Paz"), ("journal.html", "Journal")]
REGION_PAGES = {"cabo": "cabo.html", "lapaz": "lapaz.html"}
TITLE_PREFIX = "Christmas Trip to Mexico - "       # trimmed from blog post titles
PLURAL_STOP_DAYS = True          # stop cards say "Days 4 and 5" for a stop visited on several days
MAP_CREDITS = "Maps: relief and street basemaps by Esri (with USGS, HERE, and Garmin); roads © OpenStreetMap contributors, routed with OSRM."

# ---- Photos
# PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
# photos in the order they appear in the post). To swap a photo, change its pair, move the old JPEG to the Trash,
# and run  python3 build.py photos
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

# Photo for each numbered stop
STOP_PHOTO = {"san-jose": "sanjose", "playa-grande": "landsend", "chileno": "chileno", "cabo-town": "tacostreet",
              "caimancito": "caimancito", "malecon": "lapazsign", "balandra": "balandra", "marina": "catamaran"}

# ---- Maps
# The southern tip of Baja, and one map for each region page. The overview uses shaded relief; Los Cabos and La Paz
# use Esri's light gray street basemap. A region's sights outside its map's box are drawn as numbered pointers at the
# map edge with the distance.
# bbox is (west, east, south, north); scale is the scale-bar length in miles. See trip-kit/tripkit/maps.py for all keys.
MAPS = {
    "overview": {"bbox": (-111.0, -109.25, 22.75, 24.55), "zoom": 9, "base": "relief", "width": 1100, "scale": 25,
                 "routes": ["d1", "d4", "d8"],
                 "hubs": [("sjd", "Los Cabos airport", "Days 1, 4, and 8", 18, -8, "start"),
                          ("san-jose", "San José del Cabo", "Day 1", 18, 22, "start"),
                          ("resort", "Cabo San Lucas", "Days 1–4", -18, 8, "end"),
                          ("airbnb", "La Paz", "Days 4–8", 18, 20, "start"),
                          ("balandra", "Balandra", "Day 7", 18, -6, "start")]},
    "cabo": {"bbox": (-109.99, -109.66, 22.865, 23.17), "zoom": 12, "base": "streets", "width": 1100, "scale": 2,
             "scale_corner": "br", "routes": ["d1", "d2", "d4"]},
    "lapaz": {"bbox": (-110.40, -110.22, 24.14, 24.335), "zoom": 13, "base": "streets", "width": 1100, "scale": 2,
              "scale_corner": "br", "routes": ["d5", "d7"]},
}
OVERVIEW_LABELS = [
    ('font-size="22" font-style="italic" letter-spacing="3" fill="#4d6a86" opacity=".85"',
     [(23.35, -110.6, "Pacific Ocean"), (24.0, -109.6, "Sea of Cortez"), (24.45, -110.62, "Bahía de La Paz")]),
    ('font-size="17" letter-spacing="4" fill="#3b4452" opacity=".6"', [(23.7, -110.05, "BAJA CALIFORNIA SUR")]),
]
SCALE_BAR = {"km_per_unit": 1.609, "label": "{:g} mi", "margin": 64, "corner": "bl"}
ATTRIBUTION_SIDE = "right"
OFFMAP_PINS = True

# Label positions: place id -> (dx, dy, anchor). Anything not listed goes to the right.
LABEL = {
    # Los Cabos
    "resort": (-18, 26, "end"), "cabo-town": (14, -26, "start"), "playa-grande": (20, 22, "start"), "sjd": (-18, 8, "end"), "san-jose": (-22, 8, "end"),
    # La Paz
    "airbnb": (18, 8, "start"), "malecon": (-22, 8, "end"), "marina": (-22, 8, "end"),
}

# ---- Routes (python3 build.py routes): the rental van, from the public OSRM router. Points are (lat, lon).
ROUTE_POINTS = {
    "sjd": (23.1518, -109.7215), "sanjose": (23.0618, -109.6975), "resort": (22.8792, -109.9058), "chileno": (22.9506, -109.8063),
    "lapaz": (24.1625, -110.3128), "caimancito": (24.2045, -110.3005), "balandra": (24.3215, -110.3240),
}
# key: (stops in order, label)
ROUTE_SEGMENTS = {
    "d1": (["sjd", "sanjose", "sjd", "resort"], "Day 1: the airport, San José del Cabo, and the resort"),
    "d2": (["resort", "chileno", "resort"], "Day 2: Chileno Beach"),
    "d4": (["resort", "sjd", "lapaz"], "Day 4: Cabo San Lucas to the airport and La Paz"),
    "d5": (["lapaz", "caimancito", "lapaz"], "Day 5: El Caimancito"),
    "d7": (["lapaz", "balandra", "lapaz"], "Day 7: Balandra"),
    "d8": (["lapaz", "sjd"], "Day 8: La Paz to the airport"),
}
