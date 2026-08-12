"""
layout_setup.py

Prepare an MXD so it follows the Estate Map Assistant layout standard.

Author : Darren McGranham
Project: Estate Map Assistant
"""

import arcpy

import config
import globals
import helpers


class LayoutSetup(object):
    """
    Prepare the current MXD layout for Estate Map Assistant.
    """

    def __init__(self):

        self.mxd = globals.mxd

    # ==================================================
    # PUBLIC
    # ==================================================

    def create_layout(self):
        """
        Entry point.
        """

        print("[INFO] Creating layout...")

        self.create_text_elements()

        self.rename_elements()

        self.validate_layout()

        print("[INFO] Layout setup completed.")

    # ==================================================
    # CREATE
    # ==================================================

    def create_text_elements(self):
        """
        Create required text elements.
        """

        print("[INFO] Creating text elements...")

        # TODO

    # ==================================================
    # RENAME
    # ==================================================

    def rename_elements(self):
        """
        Rename layout elements to Estate Map Assistant standard.
        """

        print("[INFO] Renaming layout elements...")

        # TODO

    # ==================================================
    # VALIDATION
    # ==================================================

    def validate_layout(self):
        """
        Validate all required layout elements exist.
        """

        print("[INFO] Validating layout...")

        # TODO