import tkinter as tk
from tkinter import ttk, messagebox
import CourseManager as cm
import helpers.index_helper as ih


root = tk.Tk()
root.title("My App")
root.configure(bg="#f4f4f4")
root.geometry("900x600")

heading  = tk.Label(text="Coding Fataka", bg="#f4f4f4", font=("Times new roman", 24, "bold"))
heading.pack()

# -----------------------------
# Search Frame
# -----------------------------

search_frame = tk.Frame(root, bg="#FF0606")
search_frame.pack(pady=30)

search_label = tk.Label(
    search_frame,
    text="Search Course:",
    font=("Time New Roman",15, "bold"),
    bg="#ff0000"
)

search_label.grid(row=0, column=0, padx=10, pady=10)

search_entry = tk.Entry(search_frame, width=35, font=("Arial", 20, "italic"))
search_entry.grid(row=0, column=1, pady=10, padx=10)

# -----------------------------
# Treeview Table
# -----------------------------

columns = ["Title", "Duration", "Course_Fee", "Status", "Rating"]

course_table = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    course_table.heading(col, text=col)
    course_table.column(col, width=150, anchor="center")

course_table.pack(padx=10, pady=10)

#functions:


def load_courses(courses):
    course_table.delete(*course_table.get_children())

    if isinstance(courses, list):
        for course in courses:
            course_table.insert(
                "",
                tk.END,
                values=(
                    course["Title"],
                    course["Duration"],
                    f"₹{course["Course_Fee"]}",
                    course["Status"],
                    course["Rating"]
                )
            )
    else:
        for course in courses.values():
            course_table.insert(
                "",
                tk.END,
                values=(
                    course["Title"],
                    course["Duration"],
                    f"₹{course["Course_Fee"]}",
                    course["Status"],
                    course["Rating"]
                )
            )

def show_active_courses():
    courses = ih.filter_by_status("Active")
    load_courses(courses)

def show_inactive_courses():
    courses = ih.filter_by_status("Inactive")
    load_courses(courses)

def search_course():
    keyword = search_entry.get().lower()
    courses = cm.search_course(keyword)
    load_courses(courses)

# -----------------------------
# Buttons
# -----------------------------
button_frame = tk.Frame(root, bg="#f4f4f4")
button_frame.pack(pady=10)


search_btn = tk.Button(
    button_frame,
    text="Search",
    width=15,
    font=("Arial", 11, "bold"),
    command=search_course
)
search_btn.grid(row=0, column=0, padx=10)

active_btn = tk.Button(
    button_frame,
    text="Show Active Courses",
    width=20,
    font=("Arial", 11, "bold"),
    command=show_active_courses
)

active_btn.grid(row=0, column=1, padx=10)

inactive_btn = tk.Button(
    button_frame,
    text="Show InActive Courses",
    width=20,
    font=("Arial", 11, "bold"),
    command=show_inactive_courses
)

inactive_btn.grid(row=0, column=2, padx=10)

root.mainloop()


