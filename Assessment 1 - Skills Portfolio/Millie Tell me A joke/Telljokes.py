import os
import ctypes
import random
import tkinter as tk
from PIL import Image, ImageTk

# Get the folder where this script is saved so all files load reliably
base_dir = os.path.dirname(os.path.abspath(__file__))

# Load the custom Jim Nightshade font on Windows from google fonts
font_path = os.path.join(base_dir, "JimNightshade-Regular.ttf")
if os.path.exists(font_path) and os.name == "nt":
    ctypes.windll.gdi32.AddFontResourceExW(font_path, 0x10, 0)
FONT = "Jim Nightshade"
WIDTH, HEIGHT = 820, 540

# All the colors to match the button and the vintage theatre background
ESPRESSO = "#2E1109"
MAROON = "#7A1220"
GOLD = "#E6B84C"
GOLD_HOVER = "#F2CA6B"
CREAM = "#FFF6E0"

# Set up the main application window
root = tk.Tk()
root.title("Millie's Comedy Theatre")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)

# Read jokes from randomJokes.txt and split each line into (setup, punchline)
with open(os.path.join(base_dir, "randomJokes.txt"), "r", encoding="utf-8") as f:
    jokes = [tuple(line.strip().split("?", 1)) for line in f if "?" in line]

current_joke = None

# Create the canvas and fit the background image edge-to-edge
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, highlightthickness=0, bd=0, bg="#1A050A")
canvas.pack(fill="both", expand=True)

bg_file = next(
    os.path.join(base_dir, f) for f in os.listdir(base_dir)
    if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".gif"))
)
bg_img = ImageTk.PhotoImage(Image.open(bg_file).convert("RGBA").resize((WIDTH, HEIGHT), Image.LANCZOS))
canvas.create_image(0, 0, anchor="nw", image=bg_img)

# to Place the heading and joke text centered inside the parchment area
CENTER_X = WIDTH // 2

canvas.create_text(
    CENTER_X, 138,
    text="Welcome to Millie's Theatre!!!",
    font=(FONT, 23, "bold"), fill=MAROON, width=480, justify="center")

setup_txt = canvas.create_text(
    CENTER_X, 198,
    text='Click "Millie tell me a Joke" to begin!',
    font=(FONT, 24), fill=ESPRESSO, width=460, justify="center")

punch_txt = canvas.create_text(
    CENTER_X, 268,
    text="",font=(FONT, 24), fill=MAROON, width=460, justify="center")

# Pick a random joke and display the setup first
def tell_joke():
    global current_joke
    current_joke = random.choice(jokes)
    setup, _ = current_joke
    canvas.itemconfig(setup_txt, text=setup.strip() + "?")
    canvas.itemconfig(punch_txt, text="...")
    punch_btn.config(state="normal")

# Reveal the punchline for the current joke
def show_punchline():
    if current_joke:
        _, punchline = current_joke
        canvas.itemconfig(punch_txt, text=punchline.strip())
        punch_btn.config(state="disabled")


# Main gold button centered below the joke text
main_btn = tk.Button(
    root, text="Millie tell me a Joke", font=(FONT, 14),
    bg=GOLD, fg=ESPRESSO, activebackground=GOLD_HOVER, activeforeground=ESPRESSO,
    relief="flat", padx=24, pady=1, cursor="hand2", command=tell_joke
)
canvas.create_window(CENTER_X, 338, window=main_btn)

# Shared styling for the three secondary maroon buttons
sub_style = {
    "font": (FONT, 13), "bg": MAROON, "fg": CREAM,
    "activebackground": "#99192A", "activeforeground": CREAM,
    "disabledforeground": "#C49A9E", "relief": "flat", "pady": 1, "cursor": "hand2"
}

punch_btn = tk.Button(root, text="Show Punchline", padx=16, state="disabled", command=show_punchline, **sub_style)
next_btn = tk.Button(root, text="Next Joke", padx=18, command=tell_joke, **sub_style)
quit_btn = tk.Button(root, text="Quit", padx=20, command=root.destroy, **sub_style)

# to Align the bottom row of buttons evenly inside the box area
canvas.create_window(CENTER_X - 145, 388, window=punch_btn)
canvas.create_window(CENTER_X + 12,  388, window=next_btn)
canvas.create_window(CENTER_X + 138, 388, window=quit_btn)

#to run the page
root.mainloop()
