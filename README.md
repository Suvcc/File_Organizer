# File Organizer Desktop App

A modern **desktop file organizer** built with **Python** and **PySide6 (Qt)**.
The application automatically organizes files into folders based on file type, helping keep directories — especially the Desktop — clean and manageable.

---

# Why This Project?
This project was created to solve a real personal problem I faced.
I often downloaded or created new files and saved them on the Desktop, which over time became cluttered and difficult to manage.

Instead of organizing files manually every few days, I decided to build a tool that automatically organizes files into folders based on their type, helping keep the Desktop clean and organized.

---

## Features

* Organizes files by category (Images, Videos, Documents, Code, etc.)
* **Dry-run mode** to preview changes before applying them
* **Overwrite protection** (auto-renames files to avoid data loss)
* GUI built with **PySide6 (Qt)**
* Windows executable (`.exe`) support
* Safe file handling using Python’s `pathlib`

---

## 🛠️ Tech Stack

* Python 3
* PySide6 (Qt for Python)
* PyInstaller

---

## 📂 Project Structure

```
FileOrganizer/
├── organizer.py
├── gui.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Run the Application (Development)

```bash
pip install -r requirements.txt
python gui.py
```

---

## 👀 Dry-Run Mode

Dry-run mode previews how files will be organized **without moving anything**, allowing safe testing before applying changes.

---

## 🔒 Overwrite Protection

If a file already exists in the destination folder, it is automatically renamed:

```
file.txt
file (1).txt
file (2).txt
```

This prevents accidental overwrites.

---

## 📦 Build Windows Executable

```bash
python -m PyInstaller --onefile --noconsole gui.py
```

The executable will be created in the `dist/` folder.

> ⚠️ Windows may display a security warning for unsigned executables. This is normal for personal projects.

---



## 📜 License

MIT License

