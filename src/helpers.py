# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
helpers.py

Common helper functions shared throughout the application.
============================================================
"""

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

# ============================================================
# REFRESH
# ============================================================

def refresh_map():
    """
    Refresh ArcMap view and Table of Contents.
    """

    arcpy.RefreshTOC()
    arcpy.RefreshActiveView()