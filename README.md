# Student Management System

A CRUD web application built with **Python**, **Flask**, **SQL** (PostgreSQL / MySQL / SQLite), and **HTML/CSS**, deployed on **Vercel**.

**Live Demo:** https://student-management-system-cyan-ten.vercel.app

## Features

- **Create** — Add new student records with server-side form validation and duplicate roll number checks.
- **Read & Search** — View all students sorted by roll number, and search by name or roll number.
- **Update** — Edit existing student details.
- **Delete** — Remove student records with confirmation.
- **Flash Notifications** — Success and error feedback messages across all actions.

## Database Support

The app automatically selects its database backend from environment variables:

1. **PostgreSQL** (`DATABASE_URL` or `POSTGRES_URL`) — Recommended for persistent cloud deployment on Vercel (e.g., Neon Postgres). Automatically creates the `students` table and seeds sample records if empty.
2. **MySQL** (`DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) — For local or hosted MySQL using `schema.sql`.
3. **SQLite** (default fallback) — Uses a local `students.db` file (or `/tmp/students.db` on Vercel when no external database URL is set) with automatic schema creation and sample seed data.

## Project Structure

```text
student-management-system/
├── app.py
├── schema.sql
├── requirements.txt
├── vercel.json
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

3. **Run immediately with SQLite (zero setup)**
   ```bash
   python app.py
   ```
   Open **http://127.0.0.1:5000** in your browser.

4. **Optional: Use MySQL or PostgreSQL**
   - For **MySQL**: copy `.env.example` to `.env`, set `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`, and run `mysql -u root -p < schema.sql`.
   - For **PostgreSQL**: set `DATABASE_URL` in `.env` (or in Vercel Project Environment Variables).
