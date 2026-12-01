# Student Management System

A command-line Student Management System built with Python and SQLite. It lets users manage student records through basic CRUD operations (Create, Read, Update, Delete), with all data stored in a SQLite database.

## Screenshots

![Main menu](screenshots/menu.png)
![Database table](screenshots/database-table.png)

## Features

- **Add Student** – Add a new student with an ID, name, age, and course. Duplicate IDs are rejected.
- **View Students** – Display all registered student records.
- **Search Student** – Find a student using their student ID.
- **Update Student** – Change a student's name, age, or course.
- **Delete Student** – Remove a student record after confirmation.
- **Input validation** – The age field keeps asking until a valid number is entered.
- **SQLite storage** – Records are saved in a database and kept between runs.

## Technologies Used

- Python 3
- SQLite (`sqlite3` module)

## Project Structure

```text
student-management-system/
├── screenshots/
├── main.py          # Menu and user interaction
├── database.py      # Database functions (SQLite)
├── .gitignore
└── README.md
```

## How to Run

1. Make sure Python 3 is installed.
2. Clone the repository and open the `student-management-system` folder.
3. Run:

   ```
   python main.py
   ```

The database file `student_management.db` is created automatically the first time you run the program.

## What I Learned

- Organizing code into functions and separate files
- Using SQL (`INSERT`, `SELECT`, `UPDATE`, `DELETE`) from Python
- Using parameterized queries to keep user input safe
- Moving a project from JSON file storage to a database