# School Management System CLI (Python)

## 📖 Overview
This is a command-line based School Management System developed in Python. The system allows administrators and students to manage academic records with persistent storage using JSON files. It follows a modular and object-oriented design.

---

## 🧠 Key Concepts Used
- Object-Oriented Programming (OOP)
- Modular architecture (multiple files)
- File handling with JSON persistence
- Logging using Python’s logging module
- CLI-based menu-driven interaction
- Data recovery and fault tolerance

---

## 🗂️ Project Structure

- `main.py` – Entry point and CLI interface
- `management.py` – Admin operations (add, remove, view students)
- `student_actions.py` – Student academic actions (marks, CGPA)
- `file_handler.py` – Data persistence and recovery
- `logger.py` – Centralized logging system
- `Metadata.json` – Stores student records

---

## ⚙️ Features

### Management Menu
- Add student
- Remove student
- Find student profile
- View all students

### Student Menu
- Add subject marks
- Update marks
- Remove subject & marks
- Calculate average
- Calculate CGPA

### System Features
- Automatic data recovery
- Persistent storage using JSON
- Detailed logging for every action
- Input validation and error handling

---

## ▶️ How to Run

```bash
python main.py
