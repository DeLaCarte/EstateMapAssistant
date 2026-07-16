# -*- coding: utf-8 -*-

import time
import Tkinter as tk

from progress_dialog import ProgressDialog


root = tk.Tk()
root.withdraw()

progress = ProgressDialog()

progress.set_status("Loading ROAD...")
time.sleep(1)

progress.set_status("Loading BLOCK...")
time.sleep(1)

progress.set_status("Refreshing ArcMap...")
time.sleep(1)

progress.finish("Opening Block Selector...")
time.sleep(1)

progress.close()