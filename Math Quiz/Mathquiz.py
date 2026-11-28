import os
import ctypes
import tkinter as tk
import random
from PIL import Image, ImageTk, ImageSequence

# Load custom font from google Fonts on Windows 
base_dir = os.path.dirname(os.path.abspath(__file__))
font_path = os.path.join(base_dir, "UnifrakturCook-Bold.ttf")

if os.path.exists(font_path):
    ctypes.windll.gdi32.AddFontResourceExW(font_path, 0x10, 0)

CUSTOM_FONT = "UnifrakturCook"
score = 0
question = 0
attempt = 0
answer = 0

# Main window
root = tk.Tk()
root.title("Pinkie's Math Quiz!")
root.geometry("750x500")
root.resizable(False, False)

# Load GIF safely relative to script location
gif_path = os.path.join(base_dir, "pink_white_floral_color_shift.gif")
gif = Image.open(gif_path)
frames = []

for frame in ImageSequence.Iterator(gif):
    img = frame.convert("RGBA").resize((750, 500))
    frames.append(ImageTk.PhotoImage(img))

bg_label = tk.Label(root)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def animate(count=0):
    bg_label.config(image=frames[count])
    root.after(100, animate, (count + 1) % len(frames))

animate()

# Load and resize the pink border image for the cards
CARD_W, CARD_H = 420, 390
border_path = os.path.join(base_dir, "cardbackground.png")
border_img = Image.open(border_path).convert("RGBA").resize((CARD_W, CARD_H))
card_border_photo = ImageTk.PhotoImage(border_img)

def create_card():
    card = tk.Frame(root, bg="white", width=CARD_W, height=CARD_H, bd=0)
    card.pack_propagate(False)
    border_label = tk.Label(card, image=card_border_photo, bg="white", bd=0)
    border_label.place(x=0, y=0, relwidth=1, relheight=1)
    return card

level = tk.StringVar()

# Display menu
def displayMenu():
    quiz.place_forget()
    results.place_forget()
    menu.place(relx=0.5, rely=0.5, anchor="center")

# Generate random numbers
def randomInt():
    if level.get() == "Easy":
        return random.randint(0, 9)
    elif level.get() == "Moderate":
        return random.randint(10, 99)
    return random.randint(1000, 9999)

# Choose operation
def decideOperation():
    return random.choice(["+", "-"])

# Start quiz
def startQuiz(difficulty):
    global score, question, attempt
    level.set(difficulty)
    score = question = attempt = 0
    menu.place_forget()
    quiz.place(relx=0.5, rely=0.5, anchor="center")
    displayProblem()

# Display question
def displayProblem():
    global answer, attempt

    attempt = 0
    a = randomInt()
    b = randomInt()
    op = decideOperation()

    answer = a + b if op == "+" else a - b

    question_label.config(
        text=f"Question {question + 1} of 10\n\n{a} {op} {b} = ?"
    )
    feedback.config(text="")
    entry.delete(0, tk.END)
    entry.focus()

# Check answer
def isCorrect():
    global score, attempt, question

    try:
        user_answer = int(entry.get())
    except ValueError:
        feedback.config(text="Please enter a valid number.")
        return

    if user_answer == answer:
        score += 10 if attempt == 0 else 5
        question += 1
        if question == 10:
            displayResults()
        else:
            displayProblem()
    elif attempt == 0:
        attempt += 1
        feedback.config(text="Incorrect! Try one more time.")
        entry.delete(0, tk.END)
    else:
        question += 1
        if question == 10:
            displayResults()
        else:
            displayProblem()

# Display results
def displayResults():
    quiz.place_forget()
    results.place(relx=0.5, rely=0.5, anchor="center")

    grade = "A+" if score > 90 else \
            "A" if score >= 80 else \
            "B" if score >= 70 else \
            "C" if score >= 60 else \
            "D" if score >= 50 else "F"

    result_label.config(
        text=f"Your final score: {score} / 100\n\nYour rank: {grade}"
    )

# Main menu card
menu = create_card()
tk.Label(
    menu,
    text="Welcome to Pinkie's Math Quiz!",
    font=(CUSTOM_FONT, 24),
    bg="white"
).pack(pady=(30, 10))
tk.Label(
    menu,
    text="Difficulty Level",
    font=(CUSTOM_FONT, 22),
    bg="white"
).pack(pady=(10, 5))
tk.Label(
    menu,
    text="Choose your difficulty:",
    font=(CUSTOM_FONT, 14),
    bg="white"
).pack(pady=(0, 12))
for i, difficulty in enumerate(["Easy", "Moderate", "Advanced"]):
    tk.Button(
        menu,
        text=f"{i + 1}. {difficulty}",
        font=(CUSTOM_FONT, 13),
        width=18,
        bg="#fff0f5",
        activebackground="#ffd6e5",
        relief="solid",
        bd=1,
        command=lambda d=difficulty: startQuiz(d)
    ).pack(pady=4)

# Quiz screen card
quiz = create_card()
question_label = tk.Label(quiz, font=(CUSTOM_FONT, 20), bg="white")
question_label.pack(pady=(35, 10))
entry = tk.Entry(quiz, font=("Arial", 15), justify="center", width=15)
entry.pack(pady=8)
entry.bind("<Return>", lambda event: isCorrect())

tk.Button(
    quiz, text="Submit Answer", font=(CUSTOM_FONT, 13), command=isCorrect
).pack(pady=8)
feedback = tk.Label(quiz, font=("Arial", 11), fg="red", bg="white")
feedback.pack(pady=5)

tk.Button(
    quiz, text="Back to Menu", font=(CUSTOM_FONT, 12), command=displayMenu
).pack(pady=5)

# Results screen card
results = create_card()

result_label = tk.Label(results, font=(CUSTOM_FONT, 20), bg="white")
result_label.pack(pady=(65, 20))

tk.Button(
    results, text="Play Again", font=(CUSTOM_FONT, 13), width=15, command=displayMenu
).pack(pady=5)

# to run the code
displayMenu()
root.mainloop()
