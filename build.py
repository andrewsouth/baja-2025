"""Build this trip site with trip-kit, the shared engine in the travel repo (../travel/trip-kit).

This trip's own settings are in trip-settings.py. Run from this folder:
  python3 build.py            build the pages (after any edit to src/, data/trip.json, or trip-settings.py)
  python3 build.py photos     download any new photo picks from the blog into images/
  python3 build.py tiles      download missing map tiles into map/tiles/ (git-ignored)
  python3 build.py routes     fetch the drives from the public OSRM router into map/route.json
  python3 build.py maps       draw the map SVGs and basemaps, then run  python3 build.py  again
  python3 build.py all        photos, tiles, maps, then pages (not routes)
Always rebuild and commit the built pages with the sources.
"""
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
kit = here.parent / "travel" / "trip-kit"
if not (kit / "tripkit").is_dir():
    sys.exit(f"trip-kit not found at {kit}. Clone the travel repo next to this one (in the same folder).")
sys.path.insert(0, str(kit))
import tripkit  # noqa: E402

tripkit.main(here, sys.argv[1:])
