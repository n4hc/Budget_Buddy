from classes import CategoryManager


from tkinter import messagebox
import tkinter as tk

tracker = CategoryManager()

### FUNCTIONS FOR GUI ###

def show_balance(content, income):
    total_expenses = 0
    for category in tracker.expenses:
        total_expenses += sum(tracker.expenses[category].values())
    balance = round(income - total_expenses, 2)

    if balance > 0:
        status = "Great! You are saving money!"
        color = "green"
    elif balance == 0:
        status = "You are breaking even!"
        color = "orange"
    else:
        status = "**WARNING** You are overspending!"
        color = "red"

    tk.Label(content,
             text= f"Total Expenses: {total_expenses:,.2f}"
             ).pack(pady=5)
    tk.Label(content,
             text= f"Your Balance is: {balance:,.2f}",
             font = ("Arial", 16, "bold"),
             fg=color
             ).pack(pady=5)
    tk.Label(content,
             text = status,
             fg = color,
             ).pack(pady=5)
    
### FILE STUFF ###

def clear_file(content, income):
    if messagebox.askyesno("Confirmation", "Delete all expenses?"):
        tracker.clear_expenses()
        write_expenses_to_file()
        show_page("Dashboard", content, income)


def read_expenses():
    try:
        with open("expenses.txt", "r", encoding="utf-8") as file:
            category = "uncategorized"

            for line in file:
                line = line.strip()

                if line == "" or line == "Expenses:":
                    continue

                if line.startswith("[") and line.endswith("]"):
                    category = line[1:-1].strip().lower()
                else:
                    expense, cost = line.rsplit(" : $", 1)
                    cost = CategoryManager.to_cents(cost) / 100
                    tracker.add_expense(category, expense.lower(), cost)

    except FileNotFoundError:
        return


def delete_expense(content, income, expense_list, expense_rows):
    selected = expense_list.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select an expense first.")
        return

    category, expense = expense_rows[selected[0]]

    if expense is None:
        messagebox.showwarning("Warning", "Select an expense, not a category.")
        return

    tracker.delete_expense(category, expense)
    write_expenses_to_file()
    show_page("Dashboard", content, income)


def add_expense(expense_entry, category_entry, result_label):
    user_input = expense_entry.get().strip()
    category = category_entry.get().strip().lower()

    if category == "":
        messagebox.showerror("Invalid input", "Please enter a category.")
        return

    parts = user_input.split()
    if len(parts) != 2 or not parts[0].isalpha():
        messagebox.showerror("Invalid input", "Please put your expense as the example: 'milk 40'")
        return

    expense = parts[0].lower()

    try:
        cost = CategoryManager.to_cents(parts[1]) / 100
    except ValueError:
        messagebox.showerror("Invalid input", "Enter a nonnegative cost with at most two decimal places.")
        return

    tracker.add_expense(category, expense, cost)
    write_expenses_to_file()

    expense_entry.delete(0, tk.END)
    result_label.config(text=f"Added {expense} ${cost:.2f} to {category}")


def write_expenses_to_file():
    with open("expenses.txt", "w", encoding="utf-8") as file:
        file.write("Expenses:\n")

        for category in tracker.expenses:
            file.write(f"[{category}]\n")

            for expense, cost in tracker.expenses[category].items():
                file.write(f"    {expense} : ${cost:.2f}\n")

            file.write("\n")


read_expenses()

### GUI STUFF ###

def continue_program(name, income, frame1, frame2, content):

    if name == "" or income == "":
        messagebox.showerror("Missing information", "Please fill in both boxes.")
        return
    
    try:
        income = CategoryManager.to_cents(income) / 100
    except ValueError:
        messagebox.showerror("Wrong input.", "Please enter a valid number for income.")
        return

    else:

        messagebox.showinfo(
            "Welcome",
            f"Hello {name}! Let's work on your budget."
        )

        frame1.pack_forget()

        frame2.pack(fill="both", expand=True)

        frame2.winfo_toplevel().geometry("700x600")

        show_page("Dashboard", content, income)
    
def show_page(page, content, income):

    for widget in content.winfo_children():
        widget.destroy()
    
    if page == "Dashboard":

        tk.Label(content, text="Welcome back!",
             font=("Arial", 24, "bold")).pack(pady=20)

        tk.Label(content,
                 text=f"Your income: ${income:,.2f}",
                 font = ("Arial", 16)
                 ).pack(pady=10)
        tk.Label(content, text="Your expenses:").pack(pady=10)


        expense_list = tk.Listbox(content,
                                  width = 40,
                                  height = 10,
                                  font = ("Arial", 12)
                                  )
        expense_list.pack(pady=10)

        expense_rows = []

        for category in tracker.expenses:
            expense_list.insert(tk.END, category.upper())
            expense_list.itemconfig(tk.END, fg="#19283b")
            expense_rows.append((category, None))

            for expense, cost in tracker.expenses[category].items():
                expense_list.insert(tk.END, f"    {expense} : ${cost:.2f}")
                expense_rows.append((category, expense))

        tk.Button(
            content,
            text="Delete selected expense",
            command=lambda: delete_expense(content, income, expense_list, expense_rows)
        ).pack(pady=5)

        tk.Button(
            content,
            text="Clear file",
            command=lambda: clear_file(content, income)
        ).pack(pady=5)


    elif page == "Add expense":
        tk.Label(content,
                 text="Add expense",
                 font=("Arial", 24, "bold")
                 ).pack(pady=20)

        tk.Label(content, text="Enter expense (e.g., milk 40)").pack(pady=5)
        expense_entry = tk.Entry(content, width=30)
        expense_entry.pack()

        tk.Label(content, text="Enter category (e.g., food)").pack(pady=5)
        category_entry = tk.Entry(content, width=30)
        category_entry.pack()

        result_label = tk.Label(content, text="", fg="green")

        tk.Button(content,
                  text="Add",
                  command=lambda: add_expense(expense_entry, category_entry, result_label)
                  ).pack(pady=5)

        result_label.pack(pady=5)

    elif page == "Summary":

        # balance = calc_balance(income, tracker)
        # status = check_balance(balance)

        tk.Label(content,
                 text="Summary of your budget",
                 font=("Arial", 24, "bold")).pack(pady=20)
        tk.Button(content,
                  text="View financial status",
                  command=lambda: show_balance(content, income)
                  ).pack(pady=5)