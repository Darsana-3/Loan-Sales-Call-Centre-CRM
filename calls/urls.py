
from django.urls import path
from . import views

urlpatterns = [
    path(
        'record-call/<int:lead_id>/',
        views.record_call,
        name='record_call'
    ),
    path(
        'my-calls/',
        views.my_calls,
        name='my_calls'
    ),
]
