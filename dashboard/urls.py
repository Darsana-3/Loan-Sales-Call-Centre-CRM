
from django.urls import path
from . import views

urlpatterns = [
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('staff-dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('my-performance/', views.my_performance, name='my_performance'),
    path('admin-mobile/', views.admin_mobile, name='admin_mobile'),

    path(
        'staff-performance-report/',
        views.staff_performance_report,
        name='staff_performance_report'
    ),
]
