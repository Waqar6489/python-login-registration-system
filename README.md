# Python Login and Registration System

## 📌 Project Overview

This project is a **command-line Login and Registration System written in Python**.
It allows users to **register an account and later log in using their credentials**.

All user data is stored in a **JSON file (`student.json`)**, which acts as a simple database.

The system performs validation for:

* Username
* Password
* Email address
* Security question

---

## ⚙️ Features

* User registration
* User login authentication
* Username validation
* Password strength validation
* Email validation
* Security question verification
* Data stored in JSON file

### Registration

Users can create a new account with:

* Username
* Password
* Email address
* Security question (favorite color)

### Login

Users can log in by entering:

* Username
* Password
* Security answer

### Data Storage

User data is saved in a **JSON file**, which allows the system to remember registered users even after the program closes.

---

## 🛠 Technologies Used

* Python
* JSON module (for storing user data)
* OS module (for checking file existence)

---

## 📂 Project Structure

```
project-folder/
│
├── login_registration.py
├── student.json
└── README.md
```

| File                    | Description                                          |
| ----------------------- | ---------------------------------------------------- |
| `login_registration.py` | Main program containing login and registration logic |
| `student.json`          | Stores registered users' data                        |
| `README.md`             | Project documentation                                |

---

## ▶️ How to Run the Program

1. Make sure **Python is installed** on your computer.
2. Download or clone the project.
3. Open a terminal in the project folder.
4. Run the program:

```
python login_registration.py
```

---

## 🧾 Program Menu

When the program starts, you will see:

```
1. Login
2. Registration
3. Exit
```

Users can choose the option by entering the corresponding number.

---

## Purpose

This project is designed for **learning Python concepts such as functions, loops, conditions, file handling, and JSON data storage**.

## Author

Waqar Ali
