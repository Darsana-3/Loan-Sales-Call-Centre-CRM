
from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.loan_applications,
        name='loan_applications'
    ),

    path(
        'update-status/<int:application_id>/',
        views.update_loan_status,
        name='update_loan_status'
    ),
]
