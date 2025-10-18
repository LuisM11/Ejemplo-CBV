import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prj_sesion13_cbv.settings')
application = get_asgi_application()
