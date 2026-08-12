# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
helpers.py

Common helper functions shared throughout the application.
============================================================
"""
import os
import arcpy

import globals
import config


# ============================================================
# INITIALIZATION
# ============================================================

def initialize_arcmap():
    """
    Initialize ArcMap objects.

    Raises:
        RuntimeError: If no MXD is currently open.
    """

    try:

        globals.mxd = arcpy.mapping.MapDocument("CURRENT")

        globals.df = arcpy.mapping.ListDataFrames(
            globals.mxd
        )[0]

    except Exception:

        raise RuntimeError(
            "Unable to initialize ArcMap.\n"
            "Please open an MXD before running Estate Map Assistant."
        )


# ============================================================
# VALIDATION
# ============================================================

def validate_map():
    """
    Validate the current ArcMap document.
    """

    if globals.mxd is None:

        raise RuntimeError(
            "No active MXD found."
        )

    if globals.df is None:

        raise RuntimeError(
            "No Data Frame found in the current MXD."
        )

# ============================================================
# SQL
# ============================================================

def make_sql(field_name, value):
    """
    Create a Definition Query.

    Example:

    make_sql("BLOCK_ID", "C3CONS")
    """

    return "\"{}\" = '{}'".format(
        field_name,
        value
    )


# ============================================================
# LAYOUT
# ============================================================

def get_layout_element(element_name):
    """
    Return a layout element by name.
    """

    elements = arcpy.mapping.ListLayoutElements(
        globals.mxd
    )

    for element in elements:

        if element.name == element_name:

            return element

    return None

def set_map_frame():
    """
    Resize and reposition the map frame.
    """

    for element in arcpy.mapping.ListLayoutElements(
        globals.mxd,
        "DATAFRAME_ELEMENT"):

        if element.name == config.MAP_FRAME_NAME:

            element.elementPositionX = x
            element.elementPositionY = y
            element.elementWidth = width
            element.elementHeight = height

            break

def set_layout_elements(position_dict):
    """
    Move layout elements to their configured positions.

    Parameters
    ----------
    position_dict : dict

        Example:

        {
            "MAP_TITLE": (1.2, 18.8),
            "LEGEND": (21.6, 1.2)
        }
    """

    for element_name, (x, y) in position_dict.items():

        element = get_layout_element(element_name)

        if element is None:
            print(
                "[WARNING] Layout element not found: {}".format(
                    element_name
                )
            )
            continue

        element.elementPositionX = x
        element.elementPositionY = y


# ============================================================
# DATA FRAME
# ============================================================

def get_dataframe():
    """
    Return the active Data Frame.
    """

    return globals.df

# ============================================================
# LAYER MANAGEMENT
# ============================================================
def add_layer(layer_path, layer_name): 
    """
    Add a shapefile into the current ArcMap document.
    """

    layer = arcpy.mapping.Layer(layer_path)

    arcpy.mapping.AddLayer(
        globals.df,
        layer,
        "AUTO_ARRANGE"
    )

    layer.name = layer_name
    globals.layers[layer_name] = layer
    refresh_map()
    return layer

def get_layer(layer_name):
    """
    Return a layer by name.
    """
    return globals.layers.get(layer_name)

def rename_loaded_layers(assignments, progress=None):
    
    """
    Rename loaded ArcMap layers according to user's
    role assignments.

    Parameters
    ----------
    assignments : dict

        Example:    
    
        {
            "block.shp": "BLOCK BOUNDARY",
            "road.shp" : "ROAD"
        }
    """
    globals.layers.clear()
    layers = arcpy.mapping.ListLayers(
        globals.mxd,
        "",
        globals.df
    )

    if progress:
        progress.log("Searching MXD. . .")

    if progress:
        progress.log(
            "{} layer(s) found.".format(
                len(layers)
            )
        )
 
    for layer in layers:
        current_name = layer.name.lower()
        for filename, role in assignments.items():
            if role == config.IGNORE_LAYER:
                continue

            expected_name = os.path.splitext(
                filename
            )[0].lower()

            if current_name == expected_name:
                layer.name = role
                globals.layers[role] = layer
                break

# ============================================================
# REFRESH
# ============================================================

def refresh_map():
    """
    Refresh ArcMap view and Table of Contents.
    """

    arcpy.RefreshTOC()
    arcpy.RefreshActiveView()

# Map

def zoom_to_layer(layer):
    """
    Zoom the current Data Frame to the selected layer.
    """
    globals.df.extent = layer.getExtent()
    
    refresh_map()

def auto_scale():
    """
    Round the current Data Frame scale to the nearest predefined scale.
    """

    current_scale = globals.df.scale

    rounded_scale = int(round(current_scale / 100.0)*100)

    globals.df.scale = rounded_scale

    print("[INFO] Current Scale: {}".format(current_scale))
    print("[INFO] Rounded Scale: {}".format(rounded_scale))

    refresh_map()

def apply_layout(layout_name):
    """
    Apply layout positions.
    """

    print("[INFO] Applying {} layout...".format(layout_name))

    # TODO