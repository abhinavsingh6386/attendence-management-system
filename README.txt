ATTENDANCE MANAGEMENT SYSTEM - MINI PROJECT
===========================================

Technology: Python Django, HTML, CSS, JavaScript, SQLite
Editor: Visual Studio Code

FEATURES
--------
1. Login/logout authentication
2. Dashboard with student, subject and attendance counts
3. Add, search and delete students
4. Add subjects and optionally assign faculty
5. Mark Present/Absent attendance subject-wise and date-wise
6. Prevent duplicate attendance for the same student, subject and date
7. Attendance percentage reports
8. Identify students below 75% attendance
9. Django Admin for managing faculty and all database records

STEP-BY-STEP SETUP (Windows)
----------------------------
1. Install Python 3.11 or newer from https://www.python.org/downloads/
   During installation, tick "Add Python to PATH".
2. Install Visual Studio Code.
3. Extract this ZIP file.
4. Open VS Code -> File -> Open Folder -> select the extracted
   attendance_management_system folder.
5. Open Terminal -> New Terminal.
6. Create a virtual environment:

   py -m venv venv

7. Activate it:

   venv\Scripts\activate

   If PowerShell blocks activation, run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   then activate again.

8. Install Django:

   py -m pip install -r requirements.txt

9. Create database tables:

   py manage.py makemigrations attendance
   py manage.py migrate

10. Create admin/login user:

   py manage.py createsuperuser

   Enter a username, email (optional), and password.
   Password characters do not appear while typing; this is normal.

11. Start the server:

   py manage.py runserver

12. Open browser:
   http://127.0.0.1:8000/

13. Login using the username and password created in step 10.

HOW TO USE
----------
1. Open Students and add student records.
2. Open Subjects and add subject records.
3. Open Mark Attendance.
4. Select a subject and date, then click Load Students.
5. Choose Present or Absent for each student and click Save Attendance.
6. Open Reports to see attendance percentages and shortage status.
7. Optional: open http://127.0.0.1:8000/admin/ to manage faculty and records.

IMPORTANT
---------
- Keep the terminal running while using the website.
- Stop the server with Ctrl + C in the terminal.
- SQLite database is created automatically as db.sqlite3.
- This is a local academic prototype. Before public deployment, configure
  production security settings, permissions and backups.
- The synopsis lists faculty/class management as broader proposed scope.
  This mini-project includes faculty records through Django Admin and a
  simple subject-to-faculty link. Additional class/section scheduling,
  student self-service login, QR and biometric features can be added later.
