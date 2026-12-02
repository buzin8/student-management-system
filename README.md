# Student Management System

A simple CRUD web application built with **Python**, **Flask**, **MySQL**, and **HTML/CSS**.

## Features

- **Create** — Add new student records with server-side form validation and duplicate roll number checks.
- **Read & Search** — View all students sorted by roll number, and search by name or roll number.
- **Update** — Edit existing student details.
- **Delete** — Remove student records with confirmation.
- **Flash Notifications** — Success and error feedback messages across all actions.

## Project Structure

```text
student_management/
├── app.py
├── schema.sql
├── requirements.txt
├── .env.example
└── templates/
    ├── base.html
    ├── index.html
    └── form.html
```

## Setup & Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/buzin8/student-management-system.git
   cd student-management-system
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   Copy `.env.example` to `.env` and set your MySQL credentials:
   ```bash
   cp .env.example .env
   ```

4. **Create the MySQL database and table**
   ```bash
   mysql -u root -p < schema.sql
   ```
   *(On Windows PowerShell: `Get-Content schema.sql | mysql -u root -p`)*

5. **Run the Flask app**
   ```bash
   python app.py
   ```
   Open **http://127.0.0.1:5000** in your browser.
