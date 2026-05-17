# Flask Blog

A small Flask blog application with user registration, login/logout, protected account access, and a Bootstrap-based interface. The project is structured as a learning-friendly Flask app with separate modules for routes, forms, models, templates, and static styling.

## Features

- Home page that renders sample blog posts.
- About page.
- User registration with username, email, password, and password confirmation.
- Login with optional "remember me" support.
- Logout support.
- Protected account page that requires authentication.
- Password hashing with Flask-Bcrypt.
- User session management with Flask-Login.
- SQLite persistence through Flask-SQLAlchemy.
- Form validation and CSRF protection through Flask-WTF.
- Bootstrap 4 layout with custom CSS.

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Bcrypt
- Flask-Login
- Flask-WTF
- WTForms
- SQLite
- Bootstrap 4

## How The App Works

The Flask application is created in `app/__init__.py`. This file configures the secret key, SQLite database URI, SQLAlchemy database object, bcrypt password hashing, and Flask-Login manager.

Routes are defined in `app/routes.py`:

- `/` and `/home` render the home page with sample in-memory posts.
- `/about` renders the about page.
- `/register` creates a new user after validating the form and hashing the password.
- `/login` authenticates an existing user and starts a login session.
- `/logout` ends the current login session.
- `/account` shows the current user's account page and requires login.

Database models are defined in `app/models.py`:

- `User` stores account data including username, email, profile image filename, hashed password, and related posts.
- `Post` stores blog post title, content, posting date, and author relationship.

Forms are defined in `app/forms.py`:

- `RegistrationForm` validates username, email, password, and password confirmation. It also prevents duplicate usernames and emails.
- `LoginForm` validates email, password, and remember-me input.

Templates extend `app/templates/layouts.html`, which provides the shared Bootstrap layout, navigation bar, flash message rendering, sidebar, and page content block.

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Database Setup

The app uses SQLite at `instance/site.db`. If the database does not exist yet, create the tables with:

```bash
python
```

Then run:

```python
from app import app, db

with app.app_context():
    db.create_all()
```

Exit the Python shell:

```python
exit()
```

## Running The App

Start the development server:

```bash
python run.py
```

The app runs at:

```text
http://localhost:8080
```

Because `run.py` uses `host='0.0.0.0'`, it is also reachable from other devices on the same network if your firewall and network settings allow it.

## Current Routes

| Route | Methods | Description |
| --- | --- | --- |
| `/` | GET | Home page |
| `/home` | GET | Home page |
| `/about` | GET | About page |
| `/register` | GET, POST | Register a new user |
| `/login` | GET, POST | Log in an existing user |
| `/logout` | GET | Log out the current user |
| `/account` | GET | Authenticated account page |

## Notes

- The home page currently displays hardcoded sample posts from `app/routes.py`, not posts from the database.
- The `Post` model exists, but there are no create/edit/delete post routes yet.
- The account page currently shows only the logged-in user's username.
- The secret key is currently hardcoded in `app/__init__.py`. For production-style usage, move it to an environment variable.
- Debug mode is enabled in `run.py`, which is useful for development but should be disabled outside local development.

## What's next?

- Load configuration from environment variables.
- Add database-backed blog post listing.
- Add create, update, and delete routes for posts.
- Add profile image upload support.
- Add tests for forms, routes, and authentication behavior.
