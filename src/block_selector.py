# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
block_selector.py

Block Selector window.

Allows the user to select a block after all required
layers have been loaded into ArcMap.
============================================================
"""

import Tkinter as tk

import config
import globals

class BlockSelector(object):

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Block Selector ({})".format(
            config.MAP_TYPES[
                globals.current_map_type]
                ["display_name"]
        ))

        width = 420
        height = 500

        self.root.geometry("{}x{}".format(width, height))
        self.root.resizable(False, False)

        self.create_widgets()

        self.result = False

    # ========================================================
    # UI
    # ========================================================

    def create_widgets(self):

        self.create_title()
        self.create_map_type()
        self.create_block_selector()
        self.create_scale()
        self.create_orientation()
        self.create_buttons()
        self.create_footer()

    # ========================================================
    # TITLE
    # ========================================================

    def create_title(self):

        tk.Label(

            self.root,

            text=config.APP_TITLE,

            font=("Arial", 16, "bold")

        ).pack(pady=(15, 5))

    # ========================================================
    # MAP TYPE
    # ========================================================

    def create_map_type(self):

        tk.Label(

            self.root,

            text="Current Map Type",

            font=("Arial", 10, "bold")

        ).pack()

        tk.Label(

            self.root,

            text=config.MAP_TYPES["inventory"]["display_name"]

        ).pack(pady=(0, 15))

    # ========================================================
    # BLOCK
    # ========================================================

    def create_block_selector(self):

        tk.Label(

            self.root,

            text="Select Block",

            font=("Arial", 10, "bold")

        ).pack()

        self.block_var = tk.StringVar()

        self.block_var.set("Loading...")

        self.block_menu = tk.OptionMenu(

            self.root,

            self.block_var,

            "Loading..."

        )

        self.block_menu.config(width=20)

        self.block_menu.pack(pady=(5, 20))

    # ========================================================
    # SCALE
    # ========================================================

    def create_scale(self):

        self.auto_round = tk.BooleanVar()

        self.auto_round.set(True)

        tk.Checkbutton(

            self.root,

            text="Auto Round Scale",

            variable=self.auto_round

        ).pack()

        tk.Label(

            self.root,

            text="Scale",

            font=("Arial", 10, "bold")

        ).pack(pady=(10, 0))

        self.scale_var = tk.StringVar()

        self.scale_var.set("5600")

        tk.Entry(

            self.root,

            textvariable=self.scale_var,

            width=15,

            justify="center"

        ).pack(pady=(5, 20))

    # ========================================================
    # ORIENTATION
    # ========================================================

    def create_orientation(self):

        tk.Label(

            self.root,

            text="Orientation",

            font=("Arial", 10, "bold")

        ).pack()

        self.orientation = tk.StringVar()

        self.orientation.set("Portrait")

        frame = tk.Frame(self.root)

        frame.pack(pady=(5, 20))

        tk.Radiobutton(

            frame,

            text="Portrait",

            variable=self.orientation,

            value="Portrait"

        ).pack(side="left", padx=10)

        tk.Radiobutton(

            frame,

            text="Landscape",

            variable=self.orientation,

            value="Landscape"

        ).pack(side="left", padx=10)

    # ========================================================
    # BUTTONS
    # ========================================================

    def create_buttons(self):

        frame = tk.Frame(self.root)

        frame.pack(pady=10)

        tk.Button(

            frame,

            text="Apply Block",

            width=18,

            command=self.apply_block

        ).pack(pady=3)

        tk.Button(

            frame,

            text="Reset Map",

            width=18,

            command=self.reset_map

        ).pack(pady=3)

    # ========================================================
    # FOOTER
    # ========================================================

    def create_footer(self):

        tk.Label(

            self.root,

            text="Made by DeLaCarte",

            fg="gray",

            font=("Arial", 8)

        ).pack(side="bottom", pady=8)

    # ========================================================
    # PLACEHOLDERS
    # ========================================================

    def apply_block(self):

        print("[INFO] Apply Block clicked.")

    def reset_map(self):

        print("[INFO] Reset Map clicked.")

    # ========================================================
    # RUN
    # ========================================================

    def run(self):

        self.root.mainloop()

        return self.result