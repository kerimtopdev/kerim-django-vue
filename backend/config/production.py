import os

import dj_database_url

from .settings import *

DEBUG = False
SECRET_KEY = os.environ['DJANGO_SECRET_KEY']
render_hostname = os.getenv('RENDER_EXTERNAL_HOSTNAME')
if render_hostname:
    ALLOWED_HOSTS = [*ALLOWED_HOSTS, render_hostname]

database_url = os.getenv('DATABASE_URL')
if database_url:
    DATABASES = {'default': dj_database_url.parse(database_url)}

MIDDLEWARE = [
    MIDDLEWARE[0],
    'whitenoise.middleware.WhiteNoiseMiddleware',
    *MIDDLEWARE[1:],
]
ROOT_URLCONF = 'config.production_urls'
WHITENOISE_ROOT = BASE_DIR / 'frontend-dist'

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
