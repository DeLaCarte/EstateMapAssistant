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

        self.scanned_files = []
        self.result = False
        self.create_widgets()

    # ========================================================
    # UI
    # ========================================================

    def create_widgets(self):
        
        self.create_title()
        self.create_map_type()
        self.create_project_folder()
        self.create_file_list()
        self.create_buttons()
        self.create_footer()
    
    def create_title(self):

        title = tk.Label(

            self.root,

            text=config.APP_TITLE,

            font=("Arial", 16, "bold")

        )

        title.pack(pady=15)

    # ----------------------------------------------------
    # Map Type
    # ----------------------------------------------------

    def create_map_type(self):

        tk.Label(

            self.root,

            text="Map Type",

            font=("Arial", 10, "bold")

        ).pack()

        self.map_types={
            "Inventory": "inventory",
            "Road Repair": "road_repair",
            "Restacked Area": "restacked_area"
        }

        options = []

        for key in sorted(config.MAP_TYPES.keys()):

            display = config.MAP_TYPES[key]["display_name"]
            self.map_types[display] = key
            options.append(display)

        self.map_type_var = tk.StringVar()
        self.map_type_var.set(options[0])
        self.map_type_menu = tk.OptionMenu(
            self.root,
            self.map_type_var,
            *options
        )
        self.map_type_menu.pack(pady=5)

    def create_project_folder(self):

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

            width=60,

            state="readonly"

        )

        self.folder_entry.pack(side="left", padx=5)

        self.browse_button = tk.Button(

            folder_frame,

            text="Browse...",

            width=10,

            command=self.browse_folder

        )

        self.browse_button.pack(side="left")

    # ----------------------------------------------------
    # Shapefile List
    # ----------------------------------------------------

    def create_file_list(self):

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

    def create_buttons(self):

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

            state="disabled",

            command=self.next_page

        )

        self.next_button.pack()

    # ----------------------------------------------------
    # Footer
    # ----------------------------------------------------

    def create_footer(self):
        footer = tk.Label(

            self.root,

            text="Made by DeLaCarté",
            fg="gray",
            font=("Arial", 8)
        )

        footer.pack(
            side="bottom", 
            pady=8
        )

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

        folder = globals.project_folder

        if not folder:
            print("[ERROR] No project folder selected.")
            return
        
        if not os.path.isdir(folder):
            print("[ERROR] Project folder does not exist.")
            return
        
        self.file_listbox.delete(0, tk.END)

        self.scanned_files = []

        for filename in sorted(os.listdir(folder)):

            if filename.lower().endswith(".shp"):

                self.scanned_files.append(filename)

                self.file_listbox.insert(
                    tk.END,

                    filename

                )
        if not self.scanned_files:

            self.file_listbox.insert(
                tk.END,
                "(no shapefiles found)"

            )

        print("[INFO] {} shapefile(s) found.".format(
            len(self.scanned_files)
        ))

        if self.scanned_files:

            self.next_button.config(state="normal")

        else:

            self.next_button.config(state="disabled")

    def next_page(self):

        #store selected map type
        globals.current_map_type = self.map_types[
            self.map_type_var.get()
        ]

        self.result = True

        print("[INFO] Opening layer assignment...")
        print("[INFO] Map Type: {}".format(
            globals.current_map_type
        ))

        self.root.destroy()
        
    # ========================================================
    # Run
    # ========================================================

    def run(self):

        self.root.mainloop()
        return self.result