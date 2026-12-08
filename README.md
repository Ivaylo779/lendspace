# LendSpace

LendSpace is a Django marketplace for lending and borrowing useful items within a community. Members can publish listings, browse items, send and manage borrow requests, save favorites, message one another, and review completed bookings.

## Features

- Django-rendered, responsive pages built with Django Templates, Django Forms, and Bootstrap 5.
- Custom user accounts and member profiles.
- Published listings with categories, condition, location, photos, and free or daily-price lending options.
- Booking requests with statuses, date ranges, owner actions, and price summaries.
- Favorites, private conversations, notifications, and booking reviews.

## Technology

- Python and Django 6.1
- PostgreSQL, configured through a database URL
- Django Templates and Forms
- Bootstrap 5.3
- Django REST Framework and drf-spectacular
- WhiteNoise for production static files
- Pillow for image fields

The pinned Python dependencies are listed in [`requirements.txt`](requirements.txt).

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

```bash
python -m pip install -r requirements.txt
```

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
```

### 5. Apply migrations and start Django

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. The Django admin is available at `/admin/`.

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

## Database notes

The custom user model is `accounts.LendSpaceUser`, configured as `AUTH_USER_MODEL`. It is used by the profile, listing, booking, messaging, and notification models. Apply the project's migrations when setting up a database, and avoid changing the user model after production data exists without a migration plan.

## License

No license file is currently included. Add a `LICENSE` file before redistributing this project if you intend to grant reuse rights.
