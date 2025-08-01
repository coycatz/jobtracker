"""
URL configuration for JobTracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.jobs_view, name='jobs_view'),
    path('recruiters/', views.recruiter_view, name='recruiter_view'),
    path('companies/', views.company_view, name='company_view'),
    # path('recruiter/<int:id>/', 'recruiter_detail_view', name='recruiter_detail_view'),
    # path('recruiter/create/', 'recruiter_create_view', name='recruiter_create_view'),
    # path('recruiter/update/<int:id>/', 'recruiter_update_view', name='recruiter_update_view'),
    # path('recruiter/delete/<int:id>/', 'recruiter_delete_view', name='recruiter_delete_view'),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
