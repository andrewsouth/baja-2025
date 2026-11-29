# Christmas in Baja 2025

The South family's Christmas trip to Baja California Sur (December 23 to 30, 2025), rebuilt as a small website from the family blog. Tour page, Los Cabos, La Paz, and a journal that links both original posts and the trip video.

```bash
python3 build.py                  # rebuild the pages from src/ and data/trip.json
python3 build.py photos           # fetch any new photo picks from the blog
python3 build.py maps              # redraw the maps (then python3 build.py)
```

Built with trip-kit, the shared engine in the private `travel` repo (`../travel/trip-kit`); this repo's own settings are in `trip-settings.py`.
