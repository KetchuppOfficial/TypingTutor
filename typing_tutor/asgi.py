"""
ASGI config for typing_tutor project.
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'typing_tutor.settings')
application = get_asgi_application()
