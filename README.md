# LendSpace

LendSpace is a Django marketplace for lending and borrowing useful items within a community. Members can publish listings, browse items, send and manage borrow requests, save favorites, message one another, and review completed bookings.

> **Borrow less. Share more.**

LendSpace is designed around neighbor-to-neighbor sharing. It does not use a shopping cart or checkout flow.

 **Live demo:** https://lendspace.onrender.com

## Features

- Django-rendered, responsive pages built with Django Templates, Django Forms, and Bootstrap 5.
- Custom user accounts and member profiles.
- Published listings with categories, condition, location, photos, and free or daily-price lending options.
- Booking requests with statuses, date ranges, owner actions, and price summaries.
- Favorites, private conversations, notifications, and booking reviews.
- Django REST Framework listing API and generated OpenAPI documentation.
- Static-file serving with WhiteNoise in production.

## Technology

- Python and Django 6.1
- PostgreSQL, configured through a database URL
- Django Templates and Forms
- Bootstrap 5.3
- Django REST Framework and drf-spectacular
- WhiteNoise for production static files
- Pillow for image fields

The pinned Python dependencies are listed in [`requirements.txt`](requirements.txt). The project does not include a Node.js build step.

## Requirements

- Python 3.12 or newer
- PostgreSQL for a local or deployed database
- Git

## Local setup

### 1. Get the code and create a virtual environment

```bash
git clone <repository-url>
cd lendspace
python -m venv .venv
```

Activate the environment:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

`requirements.txt` is currently encoded as UTF-16. Convert it to UTF-8 once before installing with pip:

```bash
python -c "from pathlib import Path; p=Path('requirements.txt'); p.write_text(p.read_text(encoding='utf-16'), encoding='utf-8')"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The conversion preserves the pinned package list; it only changes the text encoding so pip can read the file.

### 3. Create a PostgreSQL database

Create a database and a database user, then grant that user access to the database. For example, from a PostgreSQL shell:

```sql
CREATE DATABASE lendspace;
CREATE USER lendspace_user WITH PASSWORD 'replace-with-a-local-password';
GRANT ALL PRIVILEGES ON DATABASE lendspace TO lendspace_user;
```

Depending on your PostgreSQL version and setup, you may also need to grant the user permission to create objects in the database schema.

### 4. Configure environment variables

Create a `.env` file in the project root. `.env` is ignored by Git; do not commit real credentials or secret keys.

```dotenv
SECRET_KEY=replace-with-a-long-random-secret
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DEFAULT_DB_URL=postgresql://lendspace_user:replace-with-a-local-password@localhost:5432/lendspace
```

The settings currently read these variables as follows:

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Django cryptographic signing key. Keep it secret and use a unique value outside local development. |
| `DEBUG` | Debug mode is enabled only when the value is exactly `True`. Use `False` in production. |
| `ALLOWED_HOSTS` | Comma-separated hostnames accepted by Django, such as `localhost,127.0.0.1`. |
| `DEFAULT_DB_URL` | Database URL parsed by `dj-database-url`; PostgreSQL is the expected database. |

Use a URL-encoded password in `DEFAULT_DB_URL` if the password contains characters that have special meaning in URLs.

### 5. Apply migrations and start Django

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. The Django admin is available at `/admin/`.

## Common development commands

```bash
# Run the Django system checks
python manage.py check

# Apply new migrations
python manage.py migrate

# Create an admin account
python manage.py createsuperuser

# Run the project's Django tests
python manage.py test
```

The repository includes DjHTML and DjLint for Django template formatting. For example:

```bash
djhtml templates
djlint templates --profile django --reformat
```

## Application routes

The following paths are mounted in the project URL configuration. Specific route names and detail paths are defined in each app's `urls.py`.

| Area | URL prefix | What it contains |
| --- | --- | --- |
| Home and dashboard | `/`, `/dashboard/` | Home page and signed-in member dashboard |
| Listings | `/listings/` | Catalog, listing detail, create/update/delete, personal listings, and favorites |
| Categories | `/listings/categories/` | Category list and category details |
| Accounts | `/accounts/` | Registration, login/logout, profiles, and profile editing |
| Bookings | `/bookings/` | Booking list, request details, and owner actions |
| Messaging | `/messages/` | Conversations |
| Notifications | `/notifications/` | Member notifications |
| API | `/listings/api/` | Listing API endpoints |
| API schema | `/api/schema/` | OpenAPI schema |
| API documentation | `/api/schema/swagger-ui/`, `/api/schema/redoc/` | Swagger UI and ReDoc |
| Admin | `/admin/` | Django administration |

For example, the listing catalog is at `/listings/list/`, and a member's own listings are at `/listings/personal/`.

## Project layout

```text
accounts/       Custom user, profiles, authentication, and account pages
bookings/       Borrowing requests, status actions, and booking API
listings/       Listings, categories, favorites, and listing API
messaging/      Conversations and messages
notifications/  Member notifications
reviews/        Booking reviews
lendspace/      Django project settings, root URLs, and WSGI/ASGI entry points
templates/      Shared layout, reusable components, and page templates
static/css/     Shared responsive site stylesheet
media/          Local uploaded media (not tracked by Git)
build.sh        Deployment build steps
manage.py       Django management entry point
```

## Static files and uploaded media

During development, static files are served by Django's development server. When `DEBUG=False`, the settings configure `STATIC_ROOT` as `staticfiles/` and use WhiteNoise's compressed manifest storage.

The included [`build.sh`](build.sh) installs dependencies, collects static files, and applies migrations:

```bash
bash build.sh
```

Listing and profile models support uploaded images, but the project does not currently configure `MEDIA_URL`, `MEDIA_ROOT`, or a production media-storage backend. Configure persistent media storage (for example, an object-storage service) and media URL serving before relying on user uploads in production. A deployment filesystem may be ephemeral.

## Deployment

The repository supplies a build script but does not prescribe a particular hosting provider. Deploy to a host that can run Python/Django and connect to PostgreSQL.

### 1. Configure production environment variables

Set these in the hosting provider's secret/environment-variable settings:

```dotenv
SECRET_KEY=<unique-random-production-secret>
DEBUG=False
ALLOWED_HOSTS=your-domain.example,www.your-domain.example
DEFAULT_DB_URL=<provider-issued-postgresql-url>
```

Do not use the example local database credentials in production. Use a managed PostgreSQL database where possible, restrict database network access, and keep credentials out of source control.

### 2. Build and start the web process

Run the included build script as the deployment build/release command:

```bash
bash build.sh
```

It installs `requirements.txt`, runs `collectstatic --no-input`, and applies database migrations. Start the production WSGI server with:

```bash
gunicorn lendspace.wsgi:application
```

Configure the platform to route HTTPS traffic to the Gunicorn process and provide its required port binding if the platform requires one. `gunicorn` is included in `requirements.txt`.

### 3. Review production settings

Before exposing the app publicly:

- Generate a strong, unique `SECRET_KEY` and keep `DEBUG=False`.
- Set `ALLOWED_HOSTS` to the exact production hostnames.
- Terminate TLS at the host or load balancer. Review Django's HTTPS, secure-cookie, and CSRF trusted-origin settings for the deployment topology; these are not fully configured by the repository defaults.
- Configure persistent file storage for uploaded listing and profile images.
- Choose a production email backend if account or notification emails are required. The current settings define a console email backend.
- Back up PostgreSQL and test restoring those backups.

## Database notes

The custom user model is `accounts.LendSpaceUser`, configured as `AUTH_USER_MODEL`. It is used by the profile, listing, booking, messaging, and notification models. Apply the project's migrations when setting up a database, and avoid changing the user model after production data exists without a migration plan.

## License

No license file is currently included. Add a `LICENSE` file before redistributing this project if you intend to grant reuse rights.
