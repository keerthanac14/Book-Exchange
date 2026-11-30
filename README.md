# Community Library & Book Exchange Hub

A Django practical project for the Book Exchange question.

## Features
- Create, list/detail, update and delete book listings
- Owner/staff permission checks for edit and delete
- Book statuses: Available, Reserved and Borrowed
- ISBN length/digit validation (10 or 13 digits), positive edition and copy count
- Signup, login, logout and profile avatar upload/update (JPG/JPEG/PNG/WEBP, max 2 MB)
- Book borrowing/inquiry request form
- Five-record pagination with safe invalid-page handling
- Django admin and responsive HTML/CSS templates

## Run on Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Git
```bash
git init
git add .
git commit -m "Initial book exchange hub"
```
Create meaningful commits for models, CRUD, authentication and styling; then push to a GitHub repository.

## Deployment notes
Set `DEBUG=False`, a strong `DJANGO_SECRET_KEY`, and `ALLOWED_HOSTS` in the host environment. Configure a persistent production database and persistent media storage; local SQLite/media are intended for local practice. Run `python manage.py collectstatic` and use a production WSGI server such as Gunicorn.

## Practical notes
- Create an account using Sign up.
- Normal users can edit/delete only their own book listings; staff can manage all.
- Logged-in users can send a borrowing/inquiry request from a book detail page.
