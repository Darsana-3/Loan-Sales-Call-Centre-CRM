
from django.urls import path
from . import views

urlpatterns = [
    path('my-leads/', views.my_leads, name='my_leads'),

    path(
        'update-lead/<int:lead_id>/',
        views.update_lead,
        name='update_lead'
    ),

    path('follow-ups/', views.follow_ups, name='follow_ups'),

    path(
        'bulk-upload/',
        views.bulk_upload_leads,
        name='bulk_upload_leads'
    ),
]
