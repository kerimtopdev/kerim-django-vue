from django.conf import settings
from django.http import FileResponse
from django.urls import path

from .urls import urlpatterns as backend_urls


def portfolio_home(request):
    return FileResponse((settings.WHITENOISE_ROOT / 'index.html').open('rb'))


urlpatterns = [path('', portfolio_home, name='portfolio-home'), *backend_urls]
