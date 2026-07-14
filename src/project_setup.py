# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
project_setup.py

Project Setup window.
============================================================
"""


import os
import tkFileDialog

import globals
import Tkinter as tk

import config


class ProjectSetup(object):

    def __init__(self):

        self.root = tk.Tk()

        self.root.title(config.APP_TITLE)

        width = config.WINDOWS["project_setup"]["width"]
        height = config.WINDOWS["project_setup"]["height"]

        self.root.geometry("{}x{}".format(width, height))
        self.root.resizable(
            config.WINDOWS["resizable"],
            config.WINDOWS["resizable"]
        )

        self.create_widgets()

    # ========================================================
    # UI
    # ========================================================

    def create_widgets(self):

        # ----------------------------------------------------
        # Title
        # ----------------------------------------------------

        title = tk.Label(

            self.root,

            text=config.APP_TITLE,

            font=("Arial", 16, "bold")

        )

        title.pack(pady=15)

        # ----------------------------------------------------
        # Map Type
        # ----------------------------------------------------

        tk.Label(

            self.root,

            text="Map Type",

            font=("Arial", 10, "bold")

        ).pack()

        self.map_type = tk.StringVar()

        first_map = sorted(config.MAP_TYPES.keys())[0]

        self.map_type.set(first_map)

        options = []

        for key in sorted(config.MAP_TYPES.keys()):

            options.append(key)

        self.map_menu = tk.OptionMenu(

            self.root,

            self.map_type,

            *options

        )

        self.map_menu.pack(pady=5)

        # ----------------------------------------------------
        # Project Folder
        # ----------------------------------------------------

        tk.Label(

            self.root,

            text="Project Folder",

            font=("Arial", 10, "bold")

        ).pack(pady=(15, 0))

        folder_frame = tk.Frame(self.root)

        folder_frame.pack()

        self.folder_var = tk.StringVar()

        self.folder_entry = tk.Entry(

            folder_frame,

            textvariable=self.folder_var,

            width=45

        )

        self.folder_entry.pack(side="left", padx=5)

        self.browse_button = tk.Button(

            folder_frame,

            text="Browse",

            width=10,

            command=self.browse_folder

        )

        self.browse_button.pack(side="left")

        # ----------------------------------------------------
        # Shapefile List
        # ----------------------------------------------------

        tk.Label(

            self.root,

            text="Scanned Shapefiles",

            font=("Arial", 10, "bold")

        ).pack(pady=(20, 5))

        self.file_listbox = tk.Listbox(

            self.root,

            width=70,

            height=10

        )

        self.file_listbox.pack()

        self.file_listbox.insert(

            tk.END,

            "(no files scanned)"

        )

        # ----------------------------------------------------
        # Buttons
        # ----------------------------------------------------

        self.scan_button = tk.Button(

            self.root,

            text="Scan Folder",

            width=20,

            command=self.scan_folder

        )

        self.scan_button.pack(pady=(20, 5))

        self.next_button = tk.Button(

            self.root,

            text="Next",

            width=20,

            command=self.next_page

        )

        self.next_button.pack()

    # ========================================================
    # Placeholders
    # ========================================================

    def browse_folder(self):

        folder = tkFileDialog.askdirectory(

            initialdir=globals.project_folder or os.getcwd(),

            title="Select Project Folder"

        )

        if not folder:
            return

        globals.project_folder = folder

        self.folder_var.set(folder)

        print("[OK] Project folder:")
        print(folder)

    def scan_folder(self):

        pass

    def next_page(self):

        pass

    # ========================================================
    # Run
    # ========================================================

    def run(self):

        self.root.mainloop()