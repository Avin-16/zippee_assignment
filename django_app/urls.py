"""
URL configuration for django_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path("user/", include("auth_app.urls")),
    path("task_manager/", include("task_manager.urls")),
]
from django.views.generic import TemplateView
from django.http import JsonResponse
from django.conf import settings
import json
import os


def openapi_json(request):
    """Serve a static, richer OpenAPI JSON stored in `docs/openapi.json`."""
    path = os.path.join(settings.BASE_DIR, 'docs', 'openapi.json')
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        return JsonResponse({'error': 'OpenAPI file not found'}, status=404)
    return JsonResponse(data, safe=False)


urlpatterns += [
    # OpenAPI schema (JSON) — static, enriched file
    path('openapi/', openapi_json, name='openapi-schema'),

    # ReDoc UI for interactive docs
    path('docs/', TemplateView.as_view(
        template_name='redoc.html',
        extra_context={'schema_url': 'openapi-schema'}
    ), name='redoc'),
]
