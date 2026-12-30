# Django Online Course

## Project Overview

A Django learning application for browsing online courses, registering/logging in, enrolling, and completing
course questions with a results page.

## Features and Flow

- Lists courses and shows course details and lessons.
- Provides registration, login, logout, enrollment, quiz submission, and exam-result pages.
- Django admin models instructors, learners, courses, lessons, enrollments, questions, choices, and submissions.
- `populate_db.py` creates a sample course and questions for an already-existing `admin` account.

## Technology Stack

- Python and Django `>=5.2,<6.1`.
- Pillow `>=11,<12`.
- SQLite is configured by the Django project; a local `db.sqlite3` is tracked.

## Repository Structure

- `manage.py`: Django command entry point.
- `mysite/`: project settings, WSGI/ASGI, and root routes.
- `onlinecourse/`: models, views, routes, templates, migrations, and admin setup.
- `requirements.txt`: Python dependencies.
- `populate_db.py`: sample data script.
- `03-admin-site.png` and `07-final.png`: project screenshots.

## Setup and Run

Install a compatible Python version and dependencies, then initialize and start the development server:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `/onlinecourse/`. The repository's `onlinecourse/tests.py` contains no tests; `python manage.py test` is
available but does not currently exercise application behavior.

## Architecture and Integrations

The `mysite` URL configuration mounts the course app at `/onlinecourse/`. Django views use session-based
authentication and ORM models backed by the configured SQLite database. There is no external API integration
in the reviewed app code.

## Roadmap and Known Limitations

- `populate_db.py` assumes an `admin` user already exists.
- The project has no application tests.
- No TODO/FIXME markers were found in the application code.

## Verification Required

The Python runtime version and production database/deployment configuration are not pinned. The checked-in
settings are development-oriented and should be reviewed before deployment.
