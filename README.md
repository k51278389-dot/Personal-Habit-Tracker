PERSONAL HABIT TRACKER AND PROGRESS DASHBOARD

PROJECT DESCRIPTION
Personal Habit Tracker is a Python command-line application that helps users create and manage habits, record daily completion, and monitor their progress over time. The application stores information locally in a JSON file.

FEATURES
The program allows users to add, view, and delete habits. Users can record whether a habit was completed on a particular date and view their tracking history. It also calculates daily progress, weekly progress, completion consistency, current streak, and best streak.

TECHNOLOGIES USED
Programming language: Python 3
Interface: Command Line Interface (CLI)
Data storage: JSON
Libraries: Python standard library modules such as json, os, and datetime. No external libraries are required.

PROJECT FILES
main.py - Runs the application and displays the menu.
habit_manager.py - Handles adding, viewing, deleting, and tracking habits.
progress.py - Calculates daily and weekly progress, consistency, and streaks.
storage.py - Creates, loads, and saves the JSON data.
habits.json - Stores habit details and tracking records.

HOW TO RUN
Install Python 3 if it is not already installed. Keep all project files in the same folder. Open a terminal in that folder and run:

python main.py

Select an option from the menu and follow the instructions displayed by the program.

DATA STORAGE
The application stores all habits and tracking records in habits.json. Keep this file in the project folder so previously saved data can be loaded when the application is started again.