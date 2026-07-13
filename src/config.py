# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
config.py

Stores all configurable settings used by the application.
============================================================
"""

# ============================================================
# APPLICATION
# ============================================================

APP_NAME = "Estate Map Assistant"
VERSION = "1.0.0"
APP_TITLE = "{} v{}".format(APP_NAME, VERSION)

# ============================================================
# MAP TYPES
# ============================================================

MAP_TYPES = {

    "inventory": {

        "display_name": "Inventory",

        "required_layers": [
            "BLOCK BOUNDARY"
        ],

        "filter_layers": [
            "BLOCK BOUNDARY",
            "PALM STAND",
            "TASKING BOUNDARY",
            "area",
            "farea",
            "road",
            "ROAD",
            "CP3_TASKING_HA",
            "CP4_TASKING_HA"
        ],

        "summary_field": "ROUND_HA"

    },

    "road_repair": {

        "display_name": "Road Repair",

        "required_layers": [
            "BLOCK BOUNDARY"
        ],

        "filter_layers": [
            "BLOCK BOUNDARY",
            "ROAD_REPAIR",
            "ROAD"
        ],

        "summary_field": "ROUND_HA"

    },

    "restacked_area": {

        "display_name": "Restacked Area",

        "required_layers": [
            "BLOCK BOUNDARY"
        ],

        "filter_layers": [
            "BLOCK BOUNDARY",
            "RESTACKED_AREA"
        ],

        "summary_field": "ROUND_HA"

    }

}

# ============================================================
# LAYOUT
# ============================================================

LAYOUT = {

    "subtitle": "BLOCK_DETAILS",
    "map_frame": "Layers",
    "title": "MAP_TITLE",
    "north_arrow": "North Arrow",
    "scale_text": "Scale Text",
    "legend": "Legend"

}

# ============================================================
# SCALE
# ============================================================

SCALE = {

    "auto_round": True,
    "nearest": 100,
    "allow_manual_input": True

}

# ============================================================
# WINDOWS
# ============================================================

WINDOWS = {

    "project_setup": {

        "width": 800,
        "height": 600

    },

    "block_selector": {

        "width": 380,
        "height": 620

    },

    "resizable": False

}

# ============================================================
# FILES
# ============================================================

SUPPORTED_FILE_TYPES = [

    ".shp"

]

IGNORE_LAYER = "Ignore"