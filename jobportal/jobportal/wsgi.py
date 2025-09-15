"""
WSGI config for jobportal project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
<<<<<<< HEAD
https://docs.djangoproject.com/en/3.0/howto/deployment/wsgi/
=======
https://docs.djangoproject.com/en/2.0/howto/deployment/wsgi/
>>>>>>> e1897e4631bb5cf96f8d3c17dcbbe99544e3f68b
"""

import os

from django.core.wsgi import get_wsgi_application

<<<<<<< HEAD
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jobportal.settings')
=======
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "jobportal.settings")
>>>>>>> e1897e4631bb5cf96f8d3c17dcbbe99544e3f68b

application = get_wsgi_application()
