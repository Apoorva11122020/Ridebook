"""ib_service URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/1.9/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  url(r'^$', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  url(r'^$', Home.as_view(), name='home')
Including another URLconf
    1. Add an import:  from blog import urls as blog_urls
    2. Import the include() function: from django.conf.urls import url, include
    3. Add a URL to urlpatterns:  url(r'^blog/', include(blog_urls))
"""
# ruff: noqa: SIM105, PERF203, F401, E402
# pylint: disable=unused-import, reimported, wrong-import-position, wrong-import-order

from django.conf import settings
from django.conf.urls import include
from django.urls import path
from django.conf.urls.static import static
from django.contrib import admin
from django.http import HttpResponse

import os

api = []

apps = list(settings.SWAGGER_UTILS['APPS'].keys())

apps += getattr(settings, 'THIRD_PARTY_SWAGGER_APPS', [])

for app_name in apps:
   
    try:
        api.append(path(app_name + '/', include(app_name + '.build.urls')))
    except ImportError:
        pass

def home(request):
    return HttpResponse("Social Network Backend is running. Go to /swagger/ to see API docs.")

urlpatterns = [
    path('',home),
    path('admin/', admin.site.urls),
    path('api/', include(api)),
]

urlpatterns += [
    path('swagger/', include('django_swagger_utils.urls', namespace='swagger_ui')),
    path('accounts/', include('django_swagger_utils.auth_urls')),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += [
        path('o/', include('oauth2_provider.urls', namespace='oauth2_provider')),
    ]
