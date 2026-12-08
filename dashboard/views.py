
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.utils import timezone

from leads.models import Lead
from calls.models import Call
from documents.models import Document
from loans.models import LoanApplication

User = get_user_model()


@login_required
def admin_dashboard(request):

    if request.user.role != 'ADMIN':
        return redirect('staff_dashboard')

    context = {
        'total_leads': Lead.objects.count(),
        'total_staff': User.objects.filter(role='STAFF').count(),
        'total_calls': Call.objects.count(),
        'total_applications': LoanApplication.objects.count(),
        'pending_documents': Document.objects.filter(
            status='PENDING'
        ).count(),
        'pending_applications': LoanApplication.objects.filter(
            status__in=['APPLIED', 'PROCESSING']
        ).count(),
    }

    return render(request, 'dashboard/admin_dashboard.html', context)


@login_required
def staff_dashboard(request):

    if request.user.role != 'STAFF':
        return redirect('admin_dashboard')

    assigned_leads = Lead.objects.filter(assigned_to=request.user)

    completed_calls = Call.objects.filter(
        staff=request.user,
        call_date__date=timezone.localdate()
    ).count()

    interested_customers = assigned_leads.filter(
        status='INTERESTED'
    ).count()

    context = {
        'assigned_leads': assigned_leads,
        'total_leads': assigned_leads.count(),
        'completed_calls': completed_calls,
        'call_progress': min(completed_calls, 100),
        'interested_customers': interested_customers,
    }

    return render(request, 'dashboard/staff_dashboard.html', context)


@login_required
def my_performance(request):

    if request.user.role != 'STAFF':
        return redirect('admin_dashboard')

    today = timezone.localdate()

    assigned_leads = Lead.objects.filter(assigned_to=request.user)

    today_calls = Call.objects.filter(
        staff=request.user,
        call_date__date=today
    ).count()

    total_calls = Call.objects.filter(staff=request.user).count()

    interested = assigned_leads.filter(status='INTERESTED').count()

    context = {
        'today_calls': today_calls,
        'total_calls': total_calls,
        'total_leads': assigned_leads.count(),
        'interested': interested,
        'call_progress': min(today_calls, 100),
    }

    return render(request, 'dashboard/my_performance.html', context)


@login_required
def admin_mobile(request):

    if request.user.role != 'ADMIN':
        return redirect('staff_dashboard')

    context = {
        'total_leads': Lead.objects.count(),
        'total_staff': User.objects.filter(role='STAFF').count(),
        'total_calls': Call.objects.count(),
        'total_applications': LoanApplication.objects.count(),
        'pending_documents': Document.objects.filter(
            status='PENDING'
        ).count(),
        'pending_applications': LoanApplication.objects.filter(
            status__in=['APPLIED', 'PROCESSING']
        ).count(),
    }

    return render(request, 'dashboard/admin_mobile.html', context)


@login_required
def staff_performance_report(request):

    if request.user.role != 'ADMIN':
        return redirect('staff_dashboard')

    today = timezone.localdate()
    staff_members = User.objects.filter(role='STAFF').order_by('username')

    staff_reports = []

    for staff in staff_members:

        assigned_leads = Lead.objects.filter(assigned_to=staff)

        today_calls = Call.objects.filter(
            staff=staff,
            call_date__date=today
        ).count()

        total_calls = Call.objects.filter(staff=staff).count()

        interested = assigned_leads.filter(
            status='INTERESTED'
        ).count()

        staff_reports.append({
            'staff': staff,
            'total_leads': assigned_leads.count(),
            'today_calls': today_calls,
            'total_calls': total_calls,
            'interested': interested,
            'call_progress': min(today_calls, 100),
        })

    context = {
        'staff_reports': staff_reports,
        'today': today,
    }

    return render(
        request,
        'dashboard/staff_performance_report.html',
        context
    )
