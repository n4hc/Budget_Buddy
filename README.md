
# BudgetBuddy — Glow-Up Edition

BudgetBuddy is a Python-based personal finance application designed to help users track expenses, organize spending, and manage their monthly budget through a simple and user-friendly graphical interface.

This project was developed as part of the CSE 1010 course at the University of Connecticut (UConn). It demonstrates how front-end development and back-end logic work together to create a functional desktop application.

## Features

- **Personalized Welcome Screen:** Collects the user's name and monthly income.
- **Dashboard:** Displays monthly income and categorized expenses.
- **Expense Management:** Allows users to add, organize, and delete expenses.
- **Custom Categories:** Allows users to create their own expense categories.
- **Budget Summary:** Calculates total expenses and the remaining balance.
- **Financial Status:** Notifies users whether they are saving money, breaking even, or overspending.
- **Data Persistence:** Automatically saves and loads expenses using a local text file.
- **Input Validation:** Detects invalid inputs and displays error messages.
- **Clear Expenses:** Allows users to reset their expense records with confirmation.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Tkinter | Graphical user interface (GUI) |
| Object-Oriented Programming | Expense and category management |
| Dictionaries | Organization of financial data |
| File Handling | Saving and retrieving expenses |
| Exception Handling | Input validation and error management |

## Project Structure

    Budget_Buddy/
    ├── classes.py
    ├── functions.py
    ├── gui.py
    ├── expenses.txt
    └── README.md

### File Descriptions

| File | Description |
|---|---|
| `classes.py` | Contains the CategoryManager class, which manages expenses, categories, and monetary input validation. |
| `functions.py` | Handles application logic, budget calculations, file management, input validation, and GUI page functionality. |
| `gui.py` | Creates the graphical interface, welcome screen, navigation sidebar, and main application window. |
| `expenses.txt` | Stores categorized expenses locally. Automatically created when expenses are saved. |
| `README.md` | Provides project documentation and instructions. |

## How It Works

The front-end and back-end work together to provide a complete budget management experience.

1. The user enters their name and monthly income.
2. The graphical interface collects the user's information.
3. The application validates and processes the input.
4. Expenses are organized into categories using dictionaries.
5. Financial information is saved to a local text file.
6. The interface displays expenses, remaining balance, and financial status.

### System Architecture

    User
      |
      v
    Graphical User Interface (gui.py)
      |
      v
    Application Logic (functions.py)
      |
      v
    Expense Management (classes.py)
      |
      v
    Local Data Storage (expenses.txt)

## Installation and Usage

### Requirements

- Python 3
- Tkinter

Tkinter is included with most standard Python installations. No third-party Python packages are required.

### Step 1 — Clone the Repository

    git clone https://github.com/n4hc/Budget_Buddy.git

### Step 2 — Open the Project Folder

    cd Budget_Buddy

### Step 3 — Run the Application

    python gui.py

On systems that use the python3 command:

    python3 gui.py

## Example of Usage

1. Enter your name and monthly income.
2. Navigate to the "Add expense" page.
3. Enter an expense using the following format:

       milk 4.99

4. Enter a category:

       food

5. Click "Add" to save the expense.
6. Return to the Dashboard to view your expenses.
7. Open the Summary page to check your financial status.

## Financial Status

The application calculates the remaining balance using:

    Balance = Monthly Income - Total Expenses

| Status | Meaning |
|---|---|
| Positive balance | You are saving money. |
| Zero balance | You are breaking even. |
| Negative balance | You are overspending. |

## Current Limitations

- Expenses are stored locally rather than in a database.
- Expense names must contain letters only and cannot contain spaces.
- Monthly income must be entered each time the application starts.
- The application does not maintain separate user accounts.

## Future Improvements

- Expense visualization through graphs and charts.
- Monthly spending history.
- Expense search and filtering.
- Custom spending limits.
- Multiple user profiles.
- Database integration.
- Improved graphical interface and dark mode.
- Export financial reports to CSV files.

## Learning Objectives

This project demonstrates practical experience with:

- Python programming
- Object-oriented programming
- Graphical user interface development
- Front-end and back-end integration
- Data structures
- File management
- Error handling
- Modular programming
- Software development

## Academic Information

- **University:** University of Connecticut (UConn)
- **Course:** CSE 1010
- **Project:** BudgetBuddy — Glow-Up Edition
- **Semester:** Fall 2026

## Project Status

Functional prototype — developed as an academic software engineering project.
