"""Passenger entry point for cPanel's "Setup Python App".

cPanel/Passenger imports the ``application`` callable from this file.
This replaces the old ``imp``-based loader (``imp`` was removed in Python 3.12).
"""
import os
import sys

# Ensure the project directory is importable.
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

# Default to production settings/DB on the server.
os.environ.setdefault('DJANGO_ENV', 'production')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'houtech.settings')

# Load environment variables from .env before Django starts (if available).
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(PROJECT_DIR, '.env'))
except ImportError:
    pass

from houtech.wsgi import application  # noqa: E402
