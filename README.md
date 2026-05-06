# Student Management System

A Django-based student management system with a responsive modern UI for managing academic student records.

## Features

- Dashboard with total students, active students, course count, and recent records
- Student list with search and filters
- Add, view, edit, and delete student records
- Student profile detail page
- Django admin support
- Responsive CSS with no frontend build step
- SQLite database for local development

## Tech Stack

- Python 3.11
- Django 5.2
- SQLite
- HTML templates and CSS

## Setup

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Run the development server:

```bash
python manage.py runserver
```

Open the app:

```text
http://127.0.0.1:8000/
```

## Admin

Create an admin user:

```bash
python manage.py createsuperuser
```

Then open:

```text
http://127.0.0.1:8000/admin/
```

## Tests

Run the test suite:

```bash
python manage.py test
```

## Project Structure

```text
config/                 Django project settings and URLs
students/               Student app with models, views, forms, admin, tests
templates/              Shared and app templates
static/css/styles.css   Application styling
manage.py               Django command entrypoint
requirements.txt        Python dependencies
```
