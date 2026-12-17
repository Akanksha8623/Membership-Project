# Gym Membership

A Django and Django REST Framework application for managing gym members. It
includes a Bootstrap 5 interface and a REST API.

## Setup

Activate the workspace virtual environment and install dependencies:

```powershell
..\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

From the folder containing `manage.py`, create the database tables and start the
development server:

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

The web interface is at `/members/`.

## API

The DRF router is mounted under `/members/`:

- `GET /members/api/members/` — list members
- `POST /members/api/members/` — create a member
- `GET /members/api/members/<id>/` — retrieve a member
- `PUT` or `PATCH /members/api/members/<id>/` — update a member
- `DELETE /members/api/members/<id>/` — delete a member

Membership type values are `Personal Trainer`, `Without Personal Trainer`, and
`Cardio`.
