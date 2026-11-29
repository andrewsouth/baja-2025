"""Build the website: src/*.html -> the four pages in the repo root (tour, Los Cabos, La Paz, journal).

GitHub Pages serves the repo root, so the built pages sit next to images/ and map/.
Run from this folder after any edit to src/ or data/trip.json:   python3 build.py
(If places, routes, or map labels change, first run:  cd map && python3 build_map.py)

The trip (places, days, photos, blog links) lives in data/trip.json. The pages pull it in with placeholders:
  {{nav}}             the shared top bar
  {{photo:name}}      images/name.jpg
  {{map:name}}        map/name.svg with its basemap (overview, cabo, lapaz)
  {{itinerary}}       the day-by-day table (tour page)
  {{days:island}}     day cards for one region (cabo, lapaz), with photos and blog links
  {{stops:island}}    numbered stop cards for one region (numbers match the map)
  {{tips}}            what we'd tell a friend (tour page)
  {{journal}}         every blog post, by day (journal page)
  {{videos}}          links to the trip videos
The build fails if a placeholder is left unfilled, if a photo is missing, or if a price ($ and a number) appears:
this is a memory book, not a budget.
"""
import datetime
import html
import json
import pathlib
import re

here = pathlib.Path(__file__).parent
SITE = "https://andrewsouth.github.io/baja-2025/"
BLOG = "https://andrewandcourtenay.blogspot.com/"
DESC = "The South family's Christmas in Baja California Sur, December 2025: Cabo San Lucas, Chileno Beach, La Paz, Balandra, and a catamaran on the Bay of La Paz."
BRAND = "Christmas in Baja 2025"

PAGES = [("index.html", "Tour"), ("cabo.html", "Los Cabos"), ("lapaz.html", "La Paz"), ("journal.html", "Journal")]
PAGE_OF = {"cabo": "cabo.html", "lapaz": "lapaz.html"}
STRIP = "Christmas Trip to Mexico - "

trip = json.loads((here / "data" / "trip.json").read_text())
PLACES = {p["id"]: p for p in trip["places"]}
ISL = trip["islands"]
NUMBERS = json.loads((here / "map" / "numbers.json").read_text())
POSTS = {p["url"].split("/")[-1][:-5]: p for p in json.loads((here / "data" / "blog-posts.json").read_text())}
# Photo for each numbered stop
STOP_PHOTO = {"san-jose": "sanjose", "playa-grande": "landsend", "chileno": "chileno", "cabo-town": "tacostreet",
              "caimancito": "caimancito", "malecon": "lapazsign", "balandra": "balandra", "marina": "catamaran"}

NAV_CSS = """
.sitenav{background:#18263a;color:#f2f1ec;font-family:Arial,Helvetica,sans-serif;font-size:.86rem;position:sticky;top:0;z-index:10}
.sitenav .in{max-width:960px;margin:0 auto;display:flex;align-items:center;gap:4px 16px;flex-wrap:wrap;padding:9px max(16px,env(safe-area-inset-right,0px)) 9px max(16px,env(safe-area-inset-left,0px))}
.sitenav .brand{font-family:Georgia,"Times New Roman",serif;font-size:1rem;color:#f2f1ec;text-decoration:none;margin-right:auto}
.sitenav a.pg{color:#b9c0c8;text-decoration:none;padding:3px 0;border-bottom:2px solid transparent;white-space:nowrap}
.sitenav a.pg:hover{color:#f2f1ec}
.sitenav a.pg[aria-current]{color:#f2f1ec;border-bottom-color:#d6b06a}
@media (max-width:640px){.sitenav .in{gap:2px 12px}.sitenav .brand{flex-basis:100%}}
body{margin:0}
@media print{.sitenav{display:none}}
"""


def esc(s): return html.escape(s or "", quote=False)


def md(s):
    """The data uses **bold** and *italic*."""
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(s))
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)


def nice_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.strftime('%a')} {d.strftime('%b')} {d.day}"


def span(day):
    if day.get("end"):
        a, b = datetime.date.fromisoformat(day["date"]), datetime.date.fromisoformat(day["end"])
        return f"{a.strftime('%b')} {a.day} to {b.day}" if a.month == b.month else f"{a.strftime('%b')} {a.day} to {b.strftime('%b')} {b.day}"
    return nice_date(day["date"])


def label(day): return f"Day {day['n']}" if isinstance(day["n"], int) else {"Go": "Going", "Home": "Home"}[day["n"]]


def badge(pid):
    for isl, nums in NUMBERS.items():
        if pid in nums:
            return f'<span class="n">{nums[pid]}</span>'
    return ""


def nav(current):
    links = "".join(f'<a class="pg" href="{f}"{" aria-current=page" if f == current else ""}>{lab}</a>' for f, lab in PAGES)
    return f'<nav class="sitenav" aria-label="Site"><div class="in"><a class="brand" href="index.html">{BRAND}</a>{links}</div></nav>'


def map_svg(name):
    return (here / "map" / f"{name}.svg").read_text().replace("{{basemap:" + name + "}}", f"map/{name}-basemap.jpg")


def post_links(day):
    return " · ".join(f'<a href="{esc(POSTS[s]["url"])}">{esc(POSTS[s]["title"].replace(STRIP, "").strip())}</a>' for s in day["posts"])


def itinerary():
    rows = ['<div class="r hd"><span>Day</span><span>What we did</span><span>Overnight</span></div>']
    for d in trip["days"]:
        c = ISL[d["island"]]["color"]
        stops = " ".join(f'{badge(p)}{esc(PLACES[p]["short"])}' for p in d["places"] if badge(p))
        page = PAGE_OF.get(d["island"], "journal.html")
        n = d["n"] if isinstance(d["n"], int) else "✈"
        rows.append(f'<div class="r"><span class="d" style="color:{c}">{n}</span>'
                    f'<div><h3><a href="{page}#day-{d["n"]}">{esc(d["title"])}</a></h3><span class="ov">{span(d)}</span>'
                    f'{"<p>" + stops + "</p>" if stops else ""}</div>'
                    f'<p class="base">{esc(d["base"] or "In the air")}</p></div>')
    return "\n".join(rows)


def days(island):
    out = ['<ol class="days">']
    for d in trip["days"]:
        if d["island"] != island:
            continue
        figs = "".join(f'<figure><img src="{{{{photo:{p}}}}}" alt="{esc(cap)}" loading="lazy"><figcaption>{esc(cap)}</figcaption></figure>'
                       for p, cap in d["photos"])
        stops = "".join(f'<li>{badge(p)}{esc(PLACES[p]["name"])}</li>' for p in d["places"] if badge(p))
        base = f'Overnight: {esc(d["base"])}' if d["base"] else ""
        out.append(f'<li class="day" id="day-{d["n"]}"><div class="dhead"><span class="dn">{label(d)}</span><h3>{esc(d["title"])}</h3>'
                   f'<span class="when">{span(d)}</span></div><p>{md(d["body"])}</p>'
                   f'<div class="strip">{figs}</div>'
                   f'{"<ul class=where>" + stops + "</ul>" if stops else ""}'
                   f'<div class="foot"><span>On the blog: {post_links(d)}</span><span>{base}</span></div></li>')
    out.append("</ol>")
    return "\n".join(out)


def stops(island):
    cards = []
    for pid, n in sorted(NUMBERS[island].items(), key=lambda kv: kv[1]):
        p = PLACES[pid]
        photo = STOP_PHOTO.get(pid)
        fig = (f'<figure><img src="{{{{photo:{photo}}}}}" alt="{esc(p["name"])}" loading="lazy"><span class="num">{n}</span></figure>'
               if photo else f'<div class="nophoto"><span class="num">{n}</span></div>')
        dayn = [str(d["n"]) for d in trip["days"] if pid in d["places"]]
        cards.append(f'<article class="stop">{fig}<div class="tx"><span class="where">{"Days" if len(dayn) > 1 else "Day"} {" and ".join(dayn)}</span>'
                     f'<h3>{esc(p["name"])}</h3><p>{md(p.get("note", ""))}</p></div></article>')
    return '<div class="stops">' + "\n".join(cards) + "</div>"


def tips():
    return '<div class="tips">' + "".join(f'<div><b>{esc(t)}</b><span>{esc(b)}</span></div>' for t, b in trip["tips"]) + "</div>"


def videos():
    return "".join(f'<a href="{esc(v["url"])}">{esc(v["title"])}</a>' for v in trip["videos"])


def journal():
    out = []
    for d in trip["days"]:
        items = "".join(f'<li><a href="{esc(POSTS[s]["url"])}">{esc(POSTS[s]["title"].replace(STRIP, "").strip())}</a></li>' for s in d["posts"])
        out.append(f'<div class="jr" id="post-{d["n"]}"><span class="d" style="color:{ISL[d["island"]]["color"]}">{label(d)}</span>'
                   f'<div><h3>{esc(d["title"])}</h3><span class="ov">{span(d)}</span><ul>{items}</ul></div></div>')
    return "\n".join(out)


for name, _ in PAGES:
    src = (here / "src" / name).read_text()
    src = src.replace("{{itinerary}}", itinerary()).replace("{{tips}}", tips()).replace("{{journal}}", journal()).replace("{{videos}}", videos())
    src = re.sub(r"\{\{days:(\w+)\}\}", lambda m: days(m.group(1)), src)
    src = re.sub(r"\{\{stops:(\w+)\}\}", lambda m: stops(m.group(1)), src)
    used = []

    def photo(m):
        used.append(m.group(1))
        assert (here / "images" / f"{m.group(1)}.jpg").exists(), m.group(1)
        return f"images/{m.group(1)}.jpg"

    src = re.sub(r"\{\{photo:(\w+)\}\}", photo, src)
    src = re.sub(r"\{\{map:(\w+)\}\}", lambda m: map_svg(m.group(1)), src)
    src = src.replace("{{nav}}", nav(name))
    src = src.replace("{{credits}}", f'Photos and stories from the family blog, <a href="{BLOG}">andrewandcourtenay.blogspot.com</a>. '
                      "Maps: relief and street basemaps by Esri (with USGS, HERE, and Garmin); roads © OpenStreetMap contributors, routed with OSRM.")
    left = re.findall(r"\{\{[^}]*\}\}", src)
    assert not left, f"{name}: unfilled {left}"
    text = re.sub(r"<style>.*?</style>|<svg.*?</svg>", "", src, flags=re.S)
    money = re.findall(r".{0,40}\$\s?\d.{0,20}", text)
    assert not money, f"{name}: no prices on this site: {money}"

    cut = src.index("</style>") + len("</style>")
    head, body = src[:cut], src[cut:]
    head = head.replace('<meta charset="utf-8">', "").replace("</style>", NAV_CSS + "</style>")
    title = re.search(r"<title>(.*?)</title>", head).group(1)
    url = SITE + ("" if name == "index.html" else name)
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{DESC}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="{SITE}images/cover.jpg">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
{head.strip()}
</head>
<body>
{body.strip()}
</body>
</html>
"""
    (here / name).write_text(page)
    print(f"{name}: {len(page) // 1024} KB, photos: {len(set(used))}")
