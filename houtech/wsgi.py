"""
WSGI config for houtech project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'houtech.settings')

application = get_wsgi_application()

# Serve uploaded media files (e.g. the gallery, portfolio images) through
# WhiteNoise in production. Django's own media serving is disabled when
# DEBUG=False, so without this the /media/ URLs would return 404 on cPanel.
try:
    from django.conf import settings
    from whitenoise import WhiteNoise

    application = WhiteNoise(application)
    if getattr(settings, 'MEDIA_ROOT', None):
        application.add_files(settings.MEDIA_ROOT, prefix=settings.MEDIA_URL)
except ImportError:
    pass
