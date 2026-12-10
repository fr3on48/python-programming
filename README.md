# PowerZone Gym Management System

## Project Description
The PowerZone Gym Management System is a terminal-based application developed using Python. It helps manage the main operations of a gym through an interactive menu.

## Project Purpose
The purpose of this project is to apply Python programming concepts to a practical gym management scenario.

## Main Features
- Register and view gym members.
- Search for members.
- Manage memberships.
- Register and manage trainers.
- Manage payments.
- Manage gym classes.
- View a gym dashboard.
- Generate management reports.

## Classes
1. Member – stores and manages member information.
2. Membership – stores membership details.
3. Trainer – stores trainer information.
4. Payment – manages payment details.
5. GymClass – stores gym class information.

## Project Files
- gymManagement_system.py - main program and interactive menu
- member.py – contains the Member class.
- membership.py – contains the Membership class.
- trainer.py – contains the Trainer class.
- payment.py – contains the Payment class.
- gym_class.py – contains the GymClass class.
- members.txt – stores member records.
- README.md – project documentation.

## How to Run
1. Open the project folder in Terminal.
2. Run: python3 gymManagement_system.py

## Main Menu
1. Register New Member
2. View Members
3. Search Member
4. Manage Memberships
5. Manage Trainers
6. Manage Payments
7. Manage Gym Classes
8. View Dashboard
9. View Reports
10. Exit

## Example Usage
To register a new member, select option 1 and enter the requested information. To view registered members, select option 2.

## File handling

- Member records are in `members.txt` and loaded automatically when the program starts 

- Other records are stored temporarily while the application is running.