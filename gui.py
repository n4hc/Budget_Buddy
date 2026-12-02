import tkinter as tk
from tkinter import messagebox

from functions import continue_program, show_page
from classes import CategoryManager

window = tk.Tk()
window.title("Budget Buddy")
window.geometry("450x350")



###-------FRAME 1-------###

frame1 = tk.Frame(window)
frame1.pack(pady=20)


welcome_label = tk.Label(
    frame1,
    text = "Welcome to Budget Buddy!\nYour Personal Budgeting Assistant",
    font=("Arial", 14)
)
welcome_label.pack(pady=20)

name_label = tk.Label(frame1, text="Enter your name:")
name_label.pack()

name_entry = tk.Entry(frame1)
name_entry.pack(pady=5)

income_label = tk.Label(frame1, text="Enter your monthly income:")
income_label.pack()

income_entry = tk.Entry(frame1)
income_entry.pack(pady=5)



continue_button = tk.Button(frame1,
    text = "Continue",
    command=lambda: continue_program(
        name_entry.get(), income_entry.get(), frame1, frame2, content
    )
)

continue_button.pack(pady=20)



###-------FRAME 2-------###

frame2 = tk.Frame(window)

sidebar = tk.Frame(frame2, bg="#19283b", width=220)
sidebar.pack(side="left", fill="y")
#sidebar.pack_propagate(False)

content = tk.Frame(frame2, bg="#f2f2f2")
content.pack(side="right", fill="both", expand=True)

dashboard_button = tk.Button(
    sidebar,
    text="Dashboard",
    command=lambda: show_page("Dashboard", content, CategoryManager.to_cents(income_entry.get()) / 100)
)
dashboard_button.pack(fill="x", padx=10, pady=10)

add_button = tk.Button(
    sidebar,
    text="Add expense",
    command=lambda: show_page("Add expense", content, CategoryManager.to_cents(income_entry.get()) / 100)
)
add_button.pack(fill="x", padx=10, pady=10)

summary_button = tk.Button(
    sidebar,
    text="Summary",
    command=lambda: show_page("Summary", content, CategoryManager.to_cents(income_entry.get()) / 100)
)
summary_button.pack(fill="x", padx=10, pady=10)







window.mainloop()