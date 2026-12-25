# Volt Ledger — Django + MySQL

A personal expense tracker rebuilt from the supplied Flask concept using Django, MySQL, HTML, CSS and JavaScript. The interface uses a dark navy canvas, electric-blue lighting, glowing accents and responsive layouts.

## Features
- Monthly dashboard totals, transaction count and highest expense
- Add expenses with category, date, amount and note
- Category spending breakdown with ranked totals and percentage bars
- Monthly activity summary and unusual-spending spotlight
- Recent transactions and filterable transaction history
- Delete transactions with confirmation
- Django admin for managing categories and expenses

## Windows setup (PowerShell)
1. Install and start MySQL Server 8. Create the database:

   ```sql
   CREATE DATABASE expense_tracker CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

2. Open this folder in VS Code and run:

   ```powershell
   python -m venv venv
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   Copy-Item .env.example .env
   ```

3. Edit `.env` and enter your MySQL password in `DB_PASSWORD`.
4. Create tables and starter categories:

   ```powershell
   python manage.py makemigrations expenses
   python manage.py migrate
   python manage.py seed_categories
   ```

5. Start the website:

   ```powershell
   python manage.py runserver
   ```

6. Open http://127.0.0.1:8000/

## Optional admin account

```powershell
python manage.py createsuperuser
```

Then visit http://127.0.0.python manage.py runserver1:8000/admin/.

## Notes
- The MySQL database must be running before Django starts.
- Do not commit `.env` or share your database password.
- This first version is a local single-user tracker; it does not include user login or multi-user data separation.
