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
# REFRESH
# ============================================================

def refresh():
    """
    Refresh ArcMap.
    """

    arcpy.RefreshTOC()
    arcpy.RefreshActiveView()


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

    Parameters:
    ----------
        layer_path : str
            Full path to the shapefile.

        layer_name : str
            Name to display inside ArcMap.

    Returns:
    -------
        arcpy.mapping.Layer
            The newly added layer.
    """

    # Create layer object
    layer = arcpy.mapping.Layer(layer_path)


    # Add layer to current dataframe
    arcpy.mapping.AddLayer(
        globals.df,
        layer,
        "AUTO_ARRANGE"
    )

    # Rename layer
    layer.name = layer_name

    # Store reference
    globals.layers[layer_name] = layer
    print("[OK] Added layer: {}".format(layer_name))
    return layer

def get_layer(layer_name):
    """
    Return a previously added layer.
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