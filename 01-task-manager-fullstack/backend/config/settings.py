import os
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent.parent
SECRET_KEY=os.getenv("DJANGO_SECRET_KEY","dev-only-change-this-key")
DEBUG=os.getenv("DJANGO_DEBUG","True")=="True"
ALLOWED_HOSTS=os.getenv("DJANGO_ALLOWED_HOSTS","localhost,127.0.0.1,backend").split(",")
INSTALLED_APPS=["django.contrib.auth","django.contrib.contenttypes","rest_framework","corsheaders","tasks"]
MIDDLEWARE=["corsheaders.middleware.CorsMiddleware","django.middleware.common.CommonMiddleware","django.middleware.security.SecurityMiddleware"]
ROOT_URLCONF="config.urls"
TEMPLATES=[]
WSGI_APPLICATION="config.wsgi.application"
if os.getenv("DB_HOST"):
 DATABASES={"default":{"ENGINE":"django.db.backends.postgresql","NAME":os.getenv("DB_NAME","taskmanager"),"USER":os.getenv("DB_USER","taskmanager"),"PASSWORD":os.getenv("DB_PASSWORD","taskmanager"),"HOST":os.getenv("DB_HOST"),"PORT":os.getenv("DB_PORT","5432")}}
else: DATABASES={"default":{"ENGINE":"django.db.backends.sqlite3","NAME":BASE_DIR/"db.sqlite3"}}
CORS_ALLOWED_ORIGINS=["http://localhost:5173"]
REST_FRAMEWORK={"DEFAULT_PERMISSION_CLASSES":["rest_framework.permissions.AllowAny"]}
LANGUAGE_CODE="fr-fr"; TIME_ZONE="Europe/Paris"; USE_I18N=True; USE_TZ=True
DEFAULT_AUTO_FIELD="django.db.models.BigAutoField"
