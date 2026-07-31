"""Idempotent schema migration entry point. Run: python migrations/migrate.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import create_app
from database import db
app=create_app()
with app.app_context(): db.create_all()
print("Database schema is current.")
