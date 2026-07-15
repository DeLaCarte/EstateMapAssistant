# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
main.py

Application entry point.
============================================================
"""

import os
import sys

# ------------------------------------------------------------
# Allow importing local modules
# ------------------------------------------------------------

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

if CURRENT_DIR not in sys.path:
    sys.path.append(CURRENT_DIR)

import arcpy

import config
import globals

from helpers import (
    initialize_arcmap,
    validate_map
)

from project_setup import ProjectSetup
from layer_assignment import LayerAssignment
from block_selector import BlockSelector

# ============================================================
# MAIN
# ============================================================

def main():
    """
    Application entry point.
    """

    try:

        print("=" * 60)
        print(config.APP_TITLE)
        print("=" * 60)

        # ----------------------------------------------------
        # Initialize ArcMap
        # ----------------------------------------------------

        initialize_arcmap()
        print("[OK] ArcMap initialized.")

        # ----------------------------------------------------
        # Validate current MXD
        # ----------------------------------------------------

        validate_map()
        print("[OK] MXD validated.")

        # ----------------------------------------------------
        # Open Project Setup
        # ----------------------------------------------------

        setup = ProjectSetup()
        if not setup.run():
            print("[INFO] Project setup canceled.")
            return
        
        # ----------------------------------------------------
        # Layer Assignment
        # ----------------------------------------------------

        assignment = LayerAssignment(
            setup.scanned_files,
            globals.current_map_type
        )

        if not assignment.run():
            print("[INFO] Layer assignment canceled.")
            return
        
        print("[INFO] Assignments Received.")

        # ----------------------------------------------------
        # Block Selector
        # ----------------------------------------------------

        selector = BlockSelector()

        selector.run()

    except Exception as e:

        arcpy.AddError(str(e))
        print(str(e))

    finally:

        globals.mxd = None
        globals.df = None


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":
    main()