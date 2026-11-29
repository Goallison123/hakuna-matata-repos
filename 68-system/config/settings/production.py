from .base import *
import dj_database_url

DEBUG = False
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "68system.rw,api.68system.rw").split(",")

# Postgres in prod
DATABASES = {
    'default': dj_database_url.parse(os.getenv("DATABASE_URL"))
}

# Security for production
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Media will be YouTube, but keep S3 ready if you need own VOD
# DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'