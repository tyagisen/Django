from .base import *

DEBUG=True
ALLOWED_HOSTS=[]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}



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