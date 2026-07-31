# Deployment guide

1. Create a PostgreSQL database (recommended for hosted deployments).
2. Set `SECRET_KEY` and `DATABASE_URL` in your host's environment settings.
3. Build with `pip install -r requirements.txt` and start with `gunicorn run:app`.
4. Run `python migrations/migrate.py` once on deployment to initialize tables.
5. Log in and replace the initial `admin/admin123` credential before granting users access.

For Render, connect the repository and use the included `render.yaml`. For Docker-based hosts, build the included `Dockerfile`; persistent volumes are required if SQLite is retained.
