"""Shared settings for the maps: the southern tip of Baja, and one map for each region page.

bbox is (west, east, south, north) in degrees. zoom is the tile zoom level. base is the Esri tile service.
The overview uses shaded relief; Los Cabos and La Paz use Esri's light gray street basemap.
"""
BASES = {"relief": "World_Shaded_Relief", "streets": "Canvas/World_Light_Gray_Base"}

MAPS = {
    "overview": {"bbox": (-111.0, -109.25, 22.75, 24.55), "zoom": 9, "base": "relief", "width": 1100},
    "cabo": {"bbox": (-109.99, -109.66, 22.865, 23.17), "zoom": 12, "base": "streets", "width": 1100},
    "lapaz": {"bbox": (-110.40, -110.22, 24.14, 24.335), "zoom": 13, "base": "streets", "width": 1100},
}
