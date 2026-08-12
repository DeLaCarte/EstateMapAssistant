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

    "default": "landscape",

    "elements": {
        "MAP_TITLE_NAME": "MAP_TITLE",
        "SUBTITLE_NAME": "BLOCK_DETAILS",
        "MAP_FRAME": "Layers",
        "NORTH_ARROW_NAME": "North Arrow",
        "SCALE_TEXT_NAME": "Scale Text",
        "LEGEND_NAME": "Legend"
    },

    "layouts": {
        "landscape": {
            "data_frame": {
                "x": 1.0,
                "y": 1.0,
                "width": 27.7,
                "height": 19.0
            },
        
            "elements":{
                "MAP_TITLE_NAME": (1.1928, 18.8574),
                "NORTH_ARROW_NAME": (27.4881, 18.5391),
                "SCALE_TEXT_NAME": (27.1282, 18.0438),
                "LEGEND_NAME": (21.6524, 1.2194)
            }
        },
        
        "portrait": {
            "data_frame": {
                "x": 1.0,
                "y": 1.0,
                "width": 19.0,
                "height": 27.7
                },
        
            "elements":{
                "MAP_TITLE_NAME": (1.1928, 27.5789),
                "NORTH_ARROW_NAME": (18.9708, 27.3189),
                "SCALE_TEXT_NAME": (18.6109, 26.8236),
                "LEGEND_NAME": (12.9585, 1.0956)
            }
        }
    }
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

SUPPORTED_FILE_TYPES = [

    ".shp"

]

IGNORE_LAYER = "Ignore"