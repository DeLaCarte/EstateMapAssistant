# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
layer_assignment.py

Assign logical roles to scanned shapefiles.
============================================================
"""
import os
import globals
import Tkinter as tk
import tkMessageBox as messagebox
from progress_dialog import ProgressDialog

import config

from helpers import (
    add_layer,
    rename_loaded_layers,
    refresh_map,
)

class LayerAssignment(object):

    def __init__(self, scanned_files, map_type):

        self.root = tk.Tk()

        self.root.title("Layer Assignment (Estate Map Assistant v1.0.0)")

        width = 700
        height = 600

        self.root.geometry("{}x{}".format(width, height))
        self.root.resizable(False, False)

        self.scanned_files = scanned_files
        self.map_type = map_type

        self.result = False

        self.role_vars = {}

        self.assignments = {}

        self.create_widgets()

    # ========================================================
    # UI
    # ========================================================

    def create_widgets(self):

        self.create_title()
        self.create_map_type()
        self.create_assignment_table()
        self.create_buttons()
        self.create_footer()

    # ========================================================
    # TITLE
    # ========================================================

    def create_title(self):

        tk.Label(

            self.root,

            text="Layer Assignment",

            font=("Arial", 16, "bold")

        ).pack(pady=15)

    # ========================================================
    # MAP TYPE
    # ========================================================

    def create_map_type(self):

        tk.Label(

            self.root,

            text="Current Map Type",

            font=("Arial", 10, "bold")

        ).pack(anchor="w", padx=20)

        display_name = config.MAP_TYPES[self.map_type]["display_name"]

        tk.Label(

            self.root,

            text=display_name,

            font=("Arial", 10)

        ).pack(anchor="w", padx=20, pady=(0, 15))

    # ========================================================
    # ASSIGNMENT TABLE
    # ========================================================

    def create_assignment_table(self):

        frame = tk.Frame(self.root)

        frame.pack(fill="both", expand=True, padx=20)

        header = tk.Frame(frame)
        header.pack(fill="x", pady=(0, 5))

        tk.Label(

            header,

            text="Scanned File",

            width=40,

            anchor="w",

            font=("Arial", 10, "bold")

        ).pack(side="left")

        tk.Label(

            header,

            text="Role",

            width=25,

            anchor="w",

            font=("Arial", 10, "bold")

        ).pack(side="left")

        role_options = [

            "Select Role..."

        ]

        role_options.extend(

            config.MAP_TYPES[self.map_type]["filter_layers"]

        )

        role_options.append(config.IGNORE_LAYER)

        for filename in self.scanned_files:

            row = tk.Frame(frame)

            row.pack(fill="x", pady=2)

            tk.Label(

                row,

                text=filename,

                width=40,

                anchor="w"

            ).pack(side="left")

            var = tk.StringVar()

            var.set(role_options[0])

            self.role_vars[filename] = var

            tk.OptionMenu(

                row,

                var,

                *role_options

            ).pack(side="left")

    # ========================================================
    # BUTTONS
    # ========================================================

    def create_buttons(self):

        frame = tk.Frame(self.root)

        frame.pack(pady=15)

        tk.Button(

            frame,

            text="Back",

            width=15,

            command=self.back

        ).pack(side="left", padx=5)

        tk.Button(

            frame,

            text="Load Layers",

            width=15,

            command=self.load_layers

        ).pack(side="left", padx=5)

    # ========================================================
    # FOOTER
    # ========================================================

    def create_footer(self):

        tk.Label(

            self.root,

            text="Made by DeLaCarté",

            fg="gray",

            font=("Arial", 8)

        ).pack(side="bottom", pady=8)

    # ========================================================
    # PLACEHOLDERS
    # ========================================================

    def back(self):

        self.result = False

        self.root.destroy()

    def load_layers(self):

        # ----------------------------------------------------
        # Store Assignments
        # ----------------------------------------------------

        self.assignments = {}

        for filename, var in self.role_vars.items():

            self.assignments[filename] = var.get()

        # ----------------------------------------------------
        # Validate
        # ----------------------------------------------------

        if not self.validate_assignments():
            return

        # ----------------------------------------------------
        # Progress Dialog
        # ----------------------------------------------------

        progress = ProgressDialog()

        progress.set_status("Preparing...")

        # ----------------------------------------------------
        # Load Layers
        # ----------------------------------------------------

        for filename, role in sorted(self.assignments.items()):

            if role == config.IGNORE_LAYER:
                continue

            full_path = os.path.join(
                globals.project_folder,
                filename
            )

            progress.set_status(
                "Loading {}...".format(role)
            )

            add_layer(
                full_path,
                role
            )

            progress.log(
                "Loaded {}".format(filename)
            )

        # ----------------------------------------------------
        # Rename Layers
        # ----------------------------------------------------

        progress.set_status(
            "Renaming layers..."
        )

        rename_loaded_layers(
            self.assignments
        )

        progress.log(
            "All layers renamed."
        )

        # ----------------------------------------------------
        # Refresh
        # ----------------------------------------------------

        progress.set_status(
            "Refreshing ArcMap..."
        )

        refresh_map()

        # ----------------------------------------------------
        # Finish
        # ----------------------------------------------------

        progress.finish(
            "Opening Block Selector..."
        )

        progress.root.after(
            800,
            progress.close
        )

        progress.root.wait_window()

        self.result = True

        self.root.destroy()

    # =======================================================
    # VALIDATION
    # =======================================================

    def validate_assignments(self):
        if not self.validate_required_layers():
            return False

        if not self.validate_duplicate_roles():
            return False

        if not self.validate_unassigned_layers():
            return False

        return True
    
    def validate_required_layers(self):
        assigned = self.assignments.values()
        required = config.MAP_TYPES[
            self.map_type
        ]["required_layers"]

        for layer in required:
            if layer not in assigned:
                messagebox.showerror(
                        "Validation Error",
                        "Missing required layer: \n\n{}".format(layer)
                    )
                return False      
        return True

    def validate_duplicate_roles(self):
        used = {}
        for filename, role in self.assignments.items():
            if role in ("Select Role...", config.IGNORE_LAYER):
                continue
            if role in used:
                messagebox.showerror(
                    "Validation Error",
                    "Duplicate role assignment: \n\n'{}' assigned to both '{}' and '{}'.".format(
                        role,
                        used[role],
                        filename
                    )
                ) 
                return False
            used[role] = filename
        return True
    
    def validate_unassigned_layers(self):
        for filename, role in self.assignments.items():
            if role == "Select Role...":
                messagebox.showerror(
                    "Validation Error",
                    "Unassigned layer: \n\n{}".format(filename)
                )
                return False
        return True
    
    # ========================================================
    # RUN
    # ========================================================

    def run(self):

        self.root.mainloop()

        return self.result