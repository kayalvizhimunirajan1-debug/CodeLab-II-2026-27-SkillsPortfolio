import os
import tkinter as tk
from tkinter import messagebox, simpledialog
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, "studentMarks.txt")
students = []
# I load the saved records first so the app has the latest student information.
def load_students():
    students.clear()
    try:
        with open(FILE, "r") as file:
            lines = file.readlines()
            for line in lines[1:]:
                data = line.strip().split(",")
                if len(data) == 6:
                    students.append({
                        "code": data[0],
                        "name": data[1],
                        "m1": int(data[2]),
                        "m2": int(data[3]),
                        "m3": int(data[4]),
                        "exam": int(data[5])
                    })
    except FileNotFoundError:
        messagebox.showerror("Error", "studentMarks.txt not found!")
# This writes the current list back into the same text file.
def save_students():
    with open(FILE, "w") as file:
        file.write(str(len(students)) + "\n")
        for s in students:
            file.write(f"{s['code']},{s['name']},{s['m1']},{s['m2']},{s['m3']},{s['exam']}\n")
    update_status()
# I keep the mark and grade calculation in one place so I can reuse it so i used if-else and elif.
def get_result(s):
    coursework = s["m1"] + s["m2"] + s["m3"]
    total = coursework + s["exam"]
    percentage = total / 160 * 100
    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"
    return coursework, percentage, grade
# This puts one student's results together in a format that is easy to read.
def show_student(s):
    coursework, percentage, grade = get_result(s)
    result = (
        f"Name: {s['name']}\n"
        f"Student Number: {s['code']}\n"
        f"Coursework: {coursework}/60\n"
        f"Exam Mark: {s['exam']}/100\n"
        f"Overall Percentage: {percentage:.2f}%\n"
        f"Grade: {grade}\n"
    )
    return result
# Show every student and work out the class average at the end.
def view_all():
    if not students:
        messagebox.showinfo("Students", "No student records found.")
        return
    result = ""
    total_percentage = 0
    for s in students:
        result += show_student(s) + "\n--------------------\n"
        total_percentage += get_result(s)[1]
    average = total_percentage / len(students)
    result += f"\nNumber of Students: {len(students)}"
    result += f"\nClass Average: {average:.2f}%"

    display(result)

# Ask for a student number and show the matching record.
def view_individual():
    code = simpledialog.askstring("Search", "Enter student number:")
    if not code:
        return

    for s in students:
        if s["code"] == code:
            display(show_student(s))
            return

    messagebox.showerror("Error", "Student not found.")

# Find the student with the biggest overall percentage.
def highest_student():
    if students:
        s = max(students, key=lambda x: get_result(x)[1])
        display("Highest Scoring Student\n\n" + show_student(s))
    else:
        messagebox.showinfo("Students", "No records found.")

# Find the student with the smallest overall percentage.
def lowest_student():
    if students:
        s = min(students, key=lambda x: get_result(x)[1])
        display("Lowest Scoring Student\n\n" + show_student(s))
    else:
        messagebox.showinfo("Students", "No records found.")

# Let the user choose which order the marks should be shown in.
def sort_students():
    order = simpledialog.askstring(
        "Sort Students",
        "Enter A for ascending or D for descending:"
    )

    if order and order.upper() in ["A", "D"]:
        students.sort(
            key=lambda x: get_result(x)[1],
            reverse=(order.upper() == "D")
        )
        view_all()
    else:
        messagebox.showerror("Error", "Enter A or D.")

# Collect the details for a new student before saving the record.
def add_student():
    code = simpledialog.askstring("Add Student", "Enter student number:")
    if not code:
        return

    if not code.isdigit() or not 1000 <= int(code) <= 9999:
        messagebox.showerror("Error", "Student number must be 1000-9999.")
        return

    if any(s["code"] == code for s in students):
        messagebox.showerror("Error", "Student number already exists.")
        return

    name = simpledialog.askstring("Add Student", "Enter student name:")
    if not name or "," in name:
        messagebox.showerror("Error", "Enter a valid name.")
        return

    marks = []
    for label, maximum in [
        ("Coursework 1", 20),
        ("Coursework 2", 20),
        ("Coursework 3", 20),
        ("Exam", 100)
    ]:
        mark = simpledialog.askinteger(
            "Add Student", f"Enter {label} mark (0-{maximum}):",
            minvalue=0, maxvalue=maximum
        )
        if mark is None:
            return
        marks.append(mark)

    students.append({
        "code": code, "name": name,
        "m1": marks[0], "m2": marks[1],
        "m3": marks[2], "exam": marks[3]
    })

    save_students()
    messagebox.showinfo("Success", "Student added successfully.")

# Check the student number first so the correct record is removed.
def delete_student():
    code = simpledialog.askstring("Delete Student", "Enter student number:")
    if not code:
        return

    for s in students:
        if s["code"] == code:
            if messagebox.askyesno("Confirm", f"Delete {s['name']}?"):
                students.remove(s)
                save_students()
                messagebox.showinfo("Success", "Student deleted.")
            return

    messagebox.showerror("Error", "Student not found.")

# Find the student, then let the user choose which detail to change.
def update_student():
    code = simpledialog.askstring("Update Student", "Enter student number:")
    if not code:
        return

    for s in students:
        if s["code"] == code:
            choice = simpledialog.askstring(
                "Update Student",
                "1. Name\n2. Coursework 1\n3. Coursework 2\n"
                "4. Coursework 3\n5. Exam Mark\n\nEnter choice:"
            )

            if choice == "1":
                name = simpledialog.askstring("Update", "Enter new name:")
                if name and "," not in name:
                    s["name"] = name

            elif choice in ["2", "3", "4", "5"]:
                fields = {"2": ("m1", 20), "3": ("m2", 20),
                          "4": ("m3", 20), "5": ("exam", 100)}
                field, maximum = fields[choice]
                mark = simpledialog.askinteger(
                    "Update", f"Enter new mark (0-{maximum}):",
                    minvalue=0, maxvalue=maximum
                )
                if mark is not None:
                    s[field] = mark
                else:
                    return
            else:
                messagebox.showerror("Error", "Invalid choice.")
                return

            save_students()
            messagebox.showinfo("Success", "Student updated.")
            return

    messagebox.showerror("Error", "Student not found.")

# Clear the old output before showing the new results.
def display(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)
    for i, line in enumerate(text.split("\n"), 1):
        if ":" in line:
            output.tag_add("label", f"{i}.0", f"{i}.{line.index(':') + 1}")
        if line.startswith("Grade: F"):
            output.tag_add("fail", f"{i}.0", f"{i}.end")

# Close the window when the Exit button is pressed.
def close_app():
    window.destroy()

# These colours are used across the window to keep the design consistent.
# Colours
NAVY, SIDE, HOVER, ACCENT, BG = "#14213d", "#1f2d3d", "#2d3f55", "#3b82f6", "#f1f5f9"

# Keep the small class summary at the top of the window up to date.
def update_status():
    avg = sum(get_result(s)[1] for s in students) / len(students) if students else 0
    stats.config(text=f"Students: {len(students)}    |    Class Average: {avg:.1f}%")

# Highlight the menu option that was clicked, then run its function.
def click(b, function):
    for x in sidebar.winfo_children():
        if isinstance(x, tk.Button):
            x.config(bg=SIDE)
    b.config(bg=ACCENT)
    function()
# Set up the main application window.
# Main window
window = tk.Tk()
window.title("BSU Student Manager")
window.geometry("950x620")
window.config(bg=BG)
# The top bar shows the app title, class summary and Exit button.
# Top header bar: title (left), exit + live stats (right)
header = tk.Frame(window, bg=NAVY)
header.pack(fill="x")
tk.Label(header, text="BSU STUDENT MANAGER", font=("Segoe UI", 18, "bold"),
         bg=NAVY, fg="white").pack(side="left", padx=25, pady=14)
tk.Button(header, text="Exit", command=close_app, font=("Segoe UI", 10, "bold"),
          bg="#e74c3c", fg="white", relief="flat", padx=18, pady=4,
          cursor="hand2").pack(side="right", padx=25)
stats = tk.Label(header, font=("Segoe UI", 10), bg=NAVY, fg="#a9c1d9")
stats.pack(side="right", padx=10)
# The menu is grouped into viewing options and record management options.
# Left sidebar menu (None = section heading)
sidebar = tk.Frame(window, bg=SIDE, width=240)
sidebar.pack(side="left", fill="y")

menu = [
    ("VIEW", None),
    ("View All Students", view_all),
    ("View Individual Student", view_individual),
    ("Highest Scoring Student", highest_student),
    ("Lowest Scoring Student", lowest_student),
    ("Sort Student Records", sort_students),
    ("MANAGE", None),
    ("Add Student", add_student),
    ("Delete Student", delete_student),
    ("Update Student", update_student)
]

for name, function in menu:
    if function is None:
        tk.Label(sidebar, text=name, font=("Segoe UI", 9, "bold"), bg=SIDE,
                 fg="#7f93a8", anchor="w").pack(fill="x", padx=25, pady=(18, 4))
        continue
    b = tk.Button(sidebar, text=name, anchor="w", font=("Segoe UI", 11),
                  bg=SIDE, fg="white", relief="flat", padx=25, pady=8,
                  activebackground=ACCENT, activeforeground="white", cursor="hand2")
    b.config(command=lambda b=b, f=function: click(b, f))
    b.pack(fill="x")
    # Hover effect (ignores the selected button)
    b.bind("<Enter>", lambda e, b=b: b["bg"] != ACCENT and b.config(bg=HOVER))
    b.bind("<Leave>", lambda e, b=b: b["bg"] == HOVER and b.config(bg=SIDE))
# This is where the student information appears; the scrollbar helps with long lists.
# Output area (white card with scrollbar)
card = tk.Frame(window, bg="white", highlightbackground="#d5dbe3", highlightthickness=1)
card.pack(side="right", fill="both", expand=True, padx=25, pady=25)
scroll = tk.Scrollbar(card)
scroll.pack(side="right", fill="y")
output = tk.Text(card, font=("Consolas", 11), bg="white", relief="flat", bd=0,
                 padx=25, pady=20, wrap="word", yscrollcommand=scroll.set)
output.pack(side="left", fill="both", expand=True)
scroll.config(command=output.yview)
# Make the labels stand out and show a failing grade in red.
# Text colours used by display()
output.tag_configure("label", foreground=ACCENT, font=("Consolas", 11, "bold"))
output.tag_configure("fail", foreground="#e74c3c", font=("Consolas", 11, "bold"))

# Load the file when the program starts, then show a welcome message.
load_students()
update_status()
display("Welcome to Student Manager!\n\nChoose an option from the menu on the left.")

window.mainloop()
