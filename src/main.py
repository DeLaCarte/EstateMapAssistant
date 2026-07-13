# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
Version : 1.0.0
Author  : Darren McGranham
============================================================

Main entry point of the application.

Workflow
--------
1. Load configuration
2. Initialize ArcMap objects
3. Open Project Setup
4. Load user-selected layers
5. Launch Block Selector
"""

import sys

import arcpy

import config
import globals

from helpers import (
    initialize_arcmap,
    validate_map
)

from project_setup import ProjectSetup

from block_selector import BlockSelector


def main():
    """Application entry point."""

    try:

        print("=" * 60)
        print("Estate Map Assistant v{}".format(config.VERSION))
        print("=" * 60)

        # --------------------------------------------------
        # Initialize ArcMap
        # --------------------------------------------------

        initialize_arcmap()

        # --------------------------------------------------
        # Validate MXD
        # --------------------------------------------------

        validate_map()

        # --------------------------------------------------
        # Project Setup
        # --------------------------------------------------

        setup = ProjectSetup()

        if not setup.run():
            print("Project setup cancelled.")
            return

        # --------------------------------------------------
        # Main UI
        # --------------------------------------------------

        app = BlockSelector()
        app.run()

    except Exception as e:

        arcpy.AddError(str(e))
        print(str(e))

    finally:

        del globals.mxd


if __name__ == "__main__":
    main()