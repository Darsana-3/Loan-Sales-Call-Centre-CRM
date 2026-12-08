
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('dashboard.urls')),
    path('', include('leads.urls')),
    path('', include('calls.urls')),
    path('documents/', include('documents.urls')),
    path('loans/', include('loans.urls')),
]
