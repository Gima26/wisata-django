from pathlib import Path
# ----- FIX UNTUK MARIADB 10.4 -----
from django.db.backends.mysql.base import DatabaseWrapper
import os

def skip_db_version_check(self):
    pass

DatabaseWrapper.check_database_version_supported = skip_db_version_check
# ----------------------------------


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Quick-start development settings - unsuitable for production
SECRET_KEY = 'django-insecure-%9o3w76%#86s@4vp5vjgqz_ol9-ct5p6)8b@8n#o5v*9)kh&j$'
DEBUG = True
ALLOWED_HOSTS = []

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'utama',
    'panneladmin',
    'pannelpengelola',
    'authlogin',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'wisata.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],  # bisa ditambahkan folder templates global jika perlu
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'panneladmin.context_processors.user_session',
            ],
        },
    },
]

WSGI_APPLICATION = 'wisata.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'wisata_db',   # nama database kamu
        'USER': 'root',        # username mysql
        'PASSWORD': 'Jorgito91',        # password mysql kamu (kosong jika tidak ada)
        'HOST': '127.0.0.1',   # server
        'PORT': '3306',        # port default MySQL
        'OPTIONS': {
            'charset': 'utf8mb4',
        }
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'

# Tambahkan folder statis tambahan (misal untuk app utama)
STATICFILES_DIRS = [
    BASE_DIR / "utama" / "static",
    BASE_DIR / "panneladmin" / "static",
    BASE_DIR / "pannelpengelola" / "static",
    BASE_DIR / "authlogin" / "static",
]

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

