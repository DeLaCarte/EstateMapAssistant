# -*- coding: utf-8 -*-
"""
============================================================
Estate Map Assistant
progress_dialog.py

Reusable progress dialog.
============================================================
"""

import Tkinter as tk

import config


class ProgressDialog(object):

    def __init__(self, title="Estate Map Assistant"):

        self.root = tk.Toplevel()

        self.root.title(title)

        self.root.geometry("520x380")
        self.root.resizable(False, False)

        # Prevent user from closing
        self.root.protocol(
            "WM_DELETE_WINDOW",
            lambda: None
        )

        # ----------------------------------------------------
        # Title
        # ----------------------------------------------------

        tk.Label(

            self.root,

            text=config.APP_TITLE,

            font=("Arial", 14, "bold")

        ).pack(pady=(15, 10))

        # ----------------------------------------------------
        # Current Task
        # ----------------------------------------------------

        tk.Label(

            self.root,

            text="Current Task",

            font=("Arial", 10, "bold")

        ).pack()

        self.status_var = tk.StringVar()

        self.status_var.set("Preparing...")

        self.status_label = tk.Label(

            self.root,

            textvariable=self.status_var,

            font=("Arial", 10),

            fg="blue"

        )

        self.status_label.pack(pady=(5, 10))

        # Separator
        tk.Frame(
            self.root,
            height=1,
            bg="gray"
        ).pack(fill="x", padx=10, pady=5)

        # Debug Log
        tk.Label(
            self.root,
            text="Debug Log",
            font=("Arial", 10, "bold")
        ). pack(anchor="w", padx=10)

        #Text Box
        self.log_text = tk.Text(
            self.root,
            width=55,
            height=10,
            state="disabled",
            wrap="word"
        )
        self.log_text.pack(padx=10, pady=(5,10), fill="both", expand=True)

        # ----------------------------------------------------
        # Footer
        # ----------------------------------------------------

        tk.Label(

            self.root,

            text="Made by DeLaCarté",

            fg="gray",

            font=("Arial", 8)

        ).pack(side="bottom", pady=8)

        self.root.update_idletasks()

    # ========================================================
    # PUBLIC
    # ========================================================

    def log(self, message):
        """
        Append a message to the debug log.
        """

        self.log_text.config(state="normal")

        self.log_text.insert(
            tk.END,
            message + "\n"
        )

        self.log_text.see(tk.END)

        self.log_text.config(state="disabled")

        self.root.update_idletasks()
    
    def set_status(self, text):

        self.status_var.set(text)

        self.log("[STATUS] {}".format(text))

        self.root.update_idletasks()

    def finish(self, text="Done."):

        """
        Final message before closing.
        """

        self.set_status(text)

    def close(self):

        """
        Close the dialog.
        """

        self.root.destroy()

