# Feedback Automation Web

Flask web migration of the supplied CustomTkinter feedback automation project. It keeps the spreadsheet reader, writer, mapper, validator, formatter, and backup services under `services/`, while replacing the desktop screens with responsive Bootstrap pages.

## Run locally

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

Open `http://127.0.0.1:5000`. First-login credentials are `admin` / `admin123`; change the account password in a production deployment.

## Deployment

Set a unique `SECRET_KEY`. For PostgreSQL, set `DATABASE_URL` to a SQLAlchemy-compatible URL, run `python migrations/migrate.py`, then start with `gunicorn run:app`. `render.yaml` and the `Dockerfile` support Render and container hosts such as Railway, Azure, AWS, and DigitalOcean.

## Security

Protected routes use Flask-Login, forms use CSRF protection, uploads are extension- and size-validated, and ORM queries use parameterized SQL.
