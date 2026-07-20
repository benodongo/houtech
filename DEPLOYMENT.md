# Deploying Houtech to cPanel (Setup Python App / Passenger)

## 1. Upload the code
- Zip the project **excluding** `.venv/`, `db.sqlite3`, `__pycache__/`, and `Projects/`.
- Upload and extract into your app folder, e.g. `/home/USER/houtech`
  (this becomes the **Application root**). Include `media/` so images/videos work.

## 2. Create the Python App (cPanel > Setup Python App)
- **Python version:** 3.10+ (3.12 supported).
- **Application root:** `houtech` (the folder you extracted to).
- **Application URL:** your domain (e.g. `houtech.co.ke`).
- **Application startup file:** `passenger_wsgi.py`
- **Application Entry point:** `application`
- Click **Create**.

## 3. Create the MySQL database (cPanel > MySQL Databases)
- Create a database + user, add the user to the database with **All Privileges**.
- Note the full names (cPanel prefixes them, e.g. `h65527c_houtech`).

## 4. Configure secrets — create `.env` in the application root
Copy `.env.example` to `.env` and fill in real values:
```
DJANGO_ENV=production
DJANGO_SECRET_KEY=<paste a fresh random key>
DJANGO_ALLOWED_HOSTS=houtech.co.ke,www.houtech.co.ke
DB_NAME=h65527c_houtech
DB_USER=h65527c_root
DB_PASSWORD=<db password>
DB_HOST=localhost
DB_PORT=3306
EMAIL_HOST_PASSWORD=<email password>
```
Generate a secret key:
```
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## 5. Install dependencies + build (cPanel terminal, inside the app's virtualenv)
In "Setup Python App", copy the **"Enter to the virtual environment"** command and run it, then:
```
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser   # optional, for /admin
```

## 6. Restart the app
- Click **Restart** in Setup Python App, or run: `touch tmp/restart.txt`

## Static & media files
- **Static** (CSS/JS/theme assets): served by **WhiteNoise** from `static/`
  after `collectstatic`. Re-run `collectstatic` whenever assets change.
- **Media** (portfolio/team/gallery uploads): served by **WhiteNoise** from
  `media/`. Because WhiteNoise reads the file list at startup, **restart the app
  after adding new media** (upload via admin, then `touch tmp/restart.txt`).

## Enabling HTTPS (after installing an SSL certificate)
Add to `.env` and restart:
```
SECURE_SSL_REDIRECT=True
SECURE_HSTS_SECONDS=31536000
```

## Notes
- `DEBUG` is automatically `False` when `DJANGO_ENV=production`.
- The old `db.sqlite3` is local-only; production uses MySQL.
- Never commit `.env` or database dumps (already in `.gitignore`).
