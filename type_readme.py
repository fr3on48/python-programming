import time
import pyautogui

README_TEXT = """# PowerZone Gym Management System

## 1. Project Overview

The PowerZone Gym Management System is a Python-based application designed to help manage the daily operations of a gym through a simple interactive menu.

The system allows users to manage members, memberships, trainers, training sessions, payments, gym classes, and attendance records.

## 2. Features

- Register, view, and search gym members.
- Register and view memberships.
- Register, view, and search trainers.
- Manage training sessions.
- Register, view, and search payments.
- Manage gym classes.
- Record and view attendance.
- Search records using IDs or names.
- View a gym dashboard and reports.
- Save and load member information using a text file.

## 3. Project Files

- `gymManagement_system.py` — Main application and interactive menu.
- `gym_management_classes.py` — Python classes used to represent gym records.
- `members.txt` — Stores saved member information and is generated when the program saves the records.

## 4. Requirements

- Python 3 installed.
- A terminal or code editor such as Visual Studio Code.

## 5. How to Run

1. Open the project folder in your terminal.
2. Run the application:

```bash
python3 gymManagement_system.py
```

3. Follow the menu instructions and enter the required option.

## 6. Example Usage

To register a new member:

1. Select option `1`.
2. Enter the member ID.
3. Enter the member's name and phone number.
4. Enter the member's age.

The system will register the member and display a confirmation message.

## 7. Technologies Used

- Python
- Object-Oriented Programming
- Text File Handling
- Exception Handling

## 8. Course

B100 – Introduction to Computer Programming with Python.
"""

print("Typing starts in 8 seconds.")
print("Click inside the README.md editor now.")
time.sleep(8)
pyautogui.write(README_TEXT, interval=0.025)
print("\nFinished typing README.md.")
