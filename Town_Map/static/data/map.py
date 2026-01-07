# Question: Mouse-based map editor with auto-save using matplotlib
# Name - ADITYA BHARDWAJ
# Section - D2
# Roll No - 08
# Course – B TECH
# Branch – CSE

import json
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import tkinter as tk
from tkinter import simpledialog
import os

# ---------------- TK SETUP ----------------
root = tk.Tk()
root.withdraw()

# ---------------- FILES ----------------
MAP_IMAGE = "map.png"
DATA_FILE = "map_data.json"

# ---------------- LOAD IMAGE ----------------
img = mpimg.imread(MAP_IMAGE)
height, width = img.shape[:2]

# ---------------- DATA ----------------
towns = []
minor_places = []

# ---------------- LOAD SAVED DATA ----------------
def load_data():
    global towns, minor_places

    if not os.path.exists(DATA_FILE):
        return

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

    towns = [(d["name"], d["x"], d["y"]) for d in data.get("towns", [])]
    minor_places = [(d["name"], d["x"], d["y"]) for d in data.get("minor_places", [])]

# ---------------- SAVE DATA ----------------
def save_data():
    data = {
        "towns": [
            {"name": name, "x": x, "y": y}
            for name, x, y in towns
        ],
        "minor_places": [
            {"name": name, "x": x, "y": y}
            for name, x, y in minor_places
        ]
    }

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ---------------- DRAW ----------------
def redraw():
    ax.clear()
    ax.imshow(img, interpolation="nearest")
    ax.set_xlim(0, width - 1)
    ax.set_ylim(height - 1, 0)
    ax.axis("off")

    for name, x, y in towns:
        ax.scatter(x, y, c="red", s=40)
        ax.text(x + 6, y - 6, name, fontsize=8, color="white")

    for name, x, y in minor_places:
        ax.scatter(x, y, c="blue", s=40)
        ax.text(x + 6, y - 6, name, fontsize=8, color="white")

    fig.canvas.draw_idle()

# ---------------- MOUSE HANDLER ----------------
def on_click(event):
    if event.inaxes != ax:
        return

    if event.xdata is None or event.ydata is None:
        return

    x, y = int(event.xdata), int(event.ydata)

    # LEFT CLICK → TOWN
    if event.button == 1:
        name = simpledialog.askstring("Town", "Enter TOWN name:")
        if name:
            towns.append((name, x, y))
            save_data()

    # RIGHT CLICK → MINOR PLACE
    elif event.button == 3:
        name = simpledialog.askstring("Minor Place", "Enter MINOR PLACE name:")
        if name:
            minor_places.append((name, x, y))
            save_data()

    redraw()

# ---------------- MAIN ----------------
load_data()

fig, ax = plt.subplots(figsize=(6, 10), dpi=100)
redraw()

fig.canvas.mpl_connect("button_press_event", on_click)
plt.show()
