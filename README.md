# 📝 Desktop To-Do List (GUI + SQLite)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter-1f6aa5)
![Database](https://img.shields.io/badge/Database-SQLite3-003B57?logo=sqlite&logoColor=white)

A modern desktop To-Do List application built with Python, **CustomTkinter**, and **SQLite**.

This project demonstrates modular architecture, relational database management, and dynamic GUI updates. It is split into separate files for database logic and the graphical interface.

---

## ✨ Features

- **Add Tasks:** Quickly add new tasks with a simple input field and button.
- **Modern GUI:** Clean interface built with `CustomTkinter` that adapts to your OS theme (Light/Dark mode).
- **Check Off Tasks:** Mark tasks as completed with a single click. The state is instantly saved to the database (no screen flickering!).
- **Delete Tasks:** Remove tasks you no longer need using the red **"X"** button.
- **Text Truncation:** Long task names are gracefully truncated to keep the interface clean and prevent buttons from being pushed off-screen.
- **SQLite Persistence:** Automatically initializes `tasks.db` on the first run, ensuring your tasks are never lost.

---

## 🛠 Tech Stack

- **Language:** Python 3.8+
- **GUI Framework:** CustomTkinter
- **Database:** SQLite3 (built-in `sqlite3` module)
- **Utilities:** Built-in `os` module for cross-platform path resolution

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Monson-MIS/To-Do-List.git
cd To-Do-List
```

### 2. Install dependencies
This project requires `customtkinter` for the graphical interface:
```bash
pip install customtkinter
```

### 3. Run the application
```bash
python run.py
```
> *Note: On macOS or Linux, you may need to use `python3 run.py`.*

---

## 📂 Project Structure

The project uses a modular structure to separate concerns:

```text
To-Do-List/
├── run.py          # Entry point to launch the app
├── app.py          # GUI logic (CustomTkinter)
├── db.py           # Database logic (SQLite3)
└── README.md       # Project documentation
```

---

## 🗄 Database Schema

The application manages a single table inside `tasks.db`:

| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | `INTEGER` | Primary Key (Auto-increment) |
| `title` | `TEXT` | Task description |
| `is_done` | `INTEGER` | Completion status (`0` = pending, `1` = completed) |

---

## 🗺 Roadmap (Future Improvements)

- [ ] Add timestamps to track when tasks were created.
- [ ] Implement task categories or priorities (High, Medium, Low).
- [ ] Add a "Clear All Completed" button.
- [ ] Add drag-and-drop reordering for tasks.

---

## 🤝 Feedback & Contributions

This project was built while practicing Python, OOP, GUI development, and SQL databases. Any constructive feedback, code review tips, or feature ideas are welcome in the **Issues** tab!
