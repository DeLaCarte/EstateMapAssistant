# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
globals.py

Stores runtime variables shared between modules.

These variables are initialized during runtime and should
not contain application configuration.

Configuration belongs in config.py.
============================================================
"""

import config

# ============================================================
# ARCMAP OBJECTS
# ============================================================

mxd = None

df = None

# ============================================================
# PROJECT
# ============================================================

project_folder = ""

current_map_type = ""

# ============================================================
# DATA
# ============================================================

layers = {}

block_lookup = {}

block_ids = []

# ============================================================
# CURRENT SELECTION
# ============================================================

current_block = ""

# MAP STATE

current_scale = None

current_orientation = config.ORIENTATION["default"]