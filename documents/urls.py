
from django.urls import path
from . import views

urlpatterns = [
    path('', views.documents_page, name='documents_page'),

    path(
        'view/<int:document_id>/',
        views.view_document,
        name='view_document'
    ),

    path(
        'update-status/<int:document_id>/',
        views.update_document_status,
        name='update_document_status'
    ),
]