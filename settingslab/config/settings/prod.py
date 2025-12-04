from .base import *
DEBUG=False
ALLOWED_HOSTS=[]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
"""Also we will learn the difference"""

'''
LATER We use this database.
DATABASES = {
    'default':{
    'ENGINE':'django.db.backends.postgresql',
    'NAME': 'mydb',
    'USER': 'myuser',
    'PASSWORD':'secret',
    'HOST':'localhost',
    'PORT':'5432',
    }
}
'''





'''
What does they do?
'''


CSRF_COOKIE_SECURE = True
SESSOION_COOKIE_SECURE=True
SECURE_HSTS_SECONDS = 3600