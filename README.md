# Zecpath Backend

Django + Django REST Framework backend for the Zecpath AI-powered hiring
platform.

## Project structure

```
zecpath_backend/
├── apps/                      # all Django apps live here (separation of concerns)
│   ├── core/                  # shared/home functionality, generic API utilities
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── utils.py           # framework-level helpers (e.g. api_response)
│   └── ats/                   # Applicant Tracking System domain
│       ├── models.py          # Employer, Candidate, Job, Application
│       ├── serializers.py
│       ├── services.py        # business logic, kept out of views
│       ├── views.py           # thin views: parse request -> call service -> respond
│       └── urls.py
├── zecpath_backend/
│   ├── settings/
│   │   ├── base.py            # shared settings, reads secrets from .env
│   │   ├── dev.py              # local development overrides
│   │   └── prod.py            # production overrides (fails fast if misconfigured)
│   ├── urls.py                 # root URL routing, includes each app's urls.py
│   ├── wsgi.py / asgi.py
├── .env                        # local secrets (gitignored, never committed)
├── .env.example                 # template for required environment variables
├── .gitignore
├── manage.py
└── requirements.txt
```

## Why this structure

- **apps/** keeps every Django app in one place instead of scattered at the
  project root, so the root directory only contains project-level config.
- **services.py** separates business rules (e.g. "a candidate can't apply to
  the same job twice") from **views.py**, which only translates HTTP requests
  into service calls and service results into responses. This keeps views
  thin and business logic testable and reusable outside the HTTP layer.
- **utils.py** in `apps/core` holds small, reusable, framework-level helpers
  (like a standard API response envelope) shared across apps.
- **settings/** is split into `base` / `dev` / `prod` instead of one
  monolithic `settings.py`, so environment-specific behavior (DEBUG,
  ALLOWED_HOSTS, security headers) is explicit and can't leak between
  environments.

## Getting started

```bash
# 1. Clone and enter the project
git clone <repository-url>
cd zecpath_backend

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# then edit .env and set a real DJANGO_SECRET_KEY

# 5. Apply migrations
python manage.py migrate

# 6. Run the development server
python manage.py runserver
```

The dev server uses `zecpath_backend.settings.dev` by default (configured in
`manage.py`). Deployment entrypoints (`wsgi.py`, `asgi.py`) use
`zecpath_backend.settings.prod`, which refuses to start without
`DJANGO_ALLOWED_HOSTS` set.

```bash
# Run the test suite
python manage.py test
```

## Environment variables

See `.env.example` for the full list. At minimum you need:

| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | Django's cryptographic signing key — required, no default |
| `DJANGO_DEBUG` | `True` locally, must be `False` in production |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated list of allowed hostnames |
| `DATABASE_URL` | `sqlite:///db.sqlite3` locally, a Postgres URL in production |

`.env` is listed in `.gitignore` and must never be committed. `.env.example`
is committed as a template with no real secrets.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/` | Health-check message |
| GET | `/api/jobs/` | List jobs (core app, Day 5) |
| POST | `/api/jobs/create/` | Create a job (core app, Day 5) |
| GET | `/api/users/test/` | Sample serializer test endpoint |
| GET | `/api/ats/jobs/` | List active job postings (ats app) |
| POST | `/api/ats/jobs/<job_id>/apply/` | Submit a candidate's application |

## Branching & commit conventions

- `main` — always deployable.
- `develop` — integration branch for day-to-day work.
- `feature/<short-description>` — one branch per feature, merged into `develop` via PR.

Commits follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add job apply endpoint with duplicate-application check
fix: correct allowed_hosts check in prod settings
refactor: move core and ats apps under apps/ package
chore: add .env.example and update .gitignore
docs: document project structure and setup steps in README
```
