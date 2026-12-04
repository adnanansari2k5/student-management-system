# Student Management System

A modular Streamlit application for student records, course enrollment, attendance, examination results and analytics. The application reads and writes **live MySQL data**; it does not silently substitute mock metrics when the database is unavailable.

## Features

- Password-protected admin login with PBKDF2-HMAC-SHA256 password hashes.
- Dashboard metrics, enrollment and course overview, recent registrations and top performers.
- Student CRUD, search/filter, profile summary and CSV export.
- Course CRUD, enrollment counts and course-wise enrollment chart.
- Attendance entry/upsert, date and course selection, history, rate calculation and trend chart.
- Examination results, validation, percentage/grade calculation, filter and CSV export.
- Six Pandas/Matplotlib analytics: admission trend, students by course, course enrollment, attendance trend, top 10 results and grade distribution.
- Parameterized SQL, relational constraints, cascading cleanup, and environment-based secrets.

## Architecture

`app.py` handles login, navigation and page routing. `database.py` is the small MySQL repository layer, responsible for connection lifecycle and parameterized reads/writes. `modules/` contains page-level application features, while `utils/` holds validation, password hashing and formatting. `database/schema.sql` defines the relational model; `database/seed_data.py` adds optional demo records. `config.py` loads local configuration from `.env`.

## Folder structure

```text
Student_Management_System/
├── app.py
├── config.py
├── database.py
├── styles.py
├── requirements.txt
├── README.md
├── .env.example
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   └── seed_data.py
├── modules/
│   ├── dashboard.py
│   ├── students.py
│   ├── courses.py
│   ├── attendance.py
│   ├── marks.py
│   └── analytics.py
└── utils/
    ├── validation.py
    └── helpers.py
```

## Requirements

- Python 3.10+
- MySQL 8.0+ (schema uses enforced `CHECK` constraints)
- pip and a terminal

## Setup

1. Create and activate a virtual environment, then install dependencies:

   ```bash
   python -m venv .venv
   # Windows: .venv\\Scripts\\activate
   # macOS/Linux:
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Create the database and tables as a MySQL administrator:

   ```bash
   mysql -u root -p < database/schema.sql
   ```

   For production, create a dedicated MySQL user with access only to `student_management` and use that account in `.env`; do not use the root account.

3. Copy `.env.example` to `.env` and fill in the database settings. Generate an admin password hash from the project root:

   ```bash
   python -c "from utils.helpers import make_password_hash; print(make_password_hash('replace-this-with-a-long-unique-password'))"
   ```

   Paste the full printed string into `ADMIN_PASSWORD_HASH`, and set `ADMIN_USERNAME`. Store `.env` securely; it is ignored by git.

4. (Optional) Add the course catalog and demo dataset:

   ```bash
   mysql -u sms_app -p student_management < database/seed.sql
   python database/seed_data.py
   ```

   `seed_data.py` creates eight courses, 50 students, 100 attendance entries and 100 marks records. It avoids duplicating the sample student set when students already exist. The sample email addresses use `example.edu.in` and are fictitious.

5. Start the application:

   ```bash
   streamlit run app.py
   ```

## Screenshots

No screenshots are bundled yet. Launch the application against a configured MySQL database and capture the dashboard and management pages for a portfolio README.

## Data and security notes

- User-provided values in SQL statements use connector parameters. Avoid building SQL strings from user input.
- Student email and course names are unique; one attendance record per student/date and one result per student/subject/exam date are enforced.
- Deleting a student deletes their attendance and marks by foreign-key cascade. Deleting a course unassigns its students rather than deleting them.
- This app is intended as a portfolio/demo starting point. For deployment, add TLS, stronger account lifecycle and rate-limiting controls, backup/restore procedures, role-based access, audit logging and secret management.
- Admin password hashes use PBKDF2; the admin username and hash are configuration values, not stored in the database. There is no hard-coded default password.

## Troubleshooting

- **Database connection failed:** check MySQL is running and verify host, port, database, username and password in `.env`.
- **Unknown database/table:** run `database/schema.sql` before starting the app.
- **Login setup warning:** generate a password hash as shown above and add it to `.env`.
- **Duplicate email/course:** each is unique by design; choose another value or update the existing record.

## Future improvements

Role-based staff accounts, audit log, pagination/server-side table filters, database migrations, attendance bulk import, scheduled backups, automated integration tests and deployment configuration.
