
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import LoanApplication
from leads.models import Lead


@login_required
def loan_applications(request):

    assigned_leads = Lead.objects.filter(
        assigned_to=request.user
    )

    if request.method == 'POST':

        lead_id = request.POST.get('lead')
        bank_name = request.POST.get('bank_name', '').strip()
        loan_type = request.POST.get('loan_type', '').strip()
        loan_amount = request.POST.get('loan_amount')

        lead = get_object_or_404(
            assigned_leads,
            id=lead_id
        )

        if not bank_name or not loan_type or not loan_amount:
            messages.error(request, 'Please fill all required fields.')

        else:
            try:
                amount = float(loan_amount)

                if amount <= 0:
                    raise ValueError

                LoanApplication.objects.create(
                    lead=lead,
                    staff=request.user,
                    bank_name=bank_name,
                    loan_type=loan_type,
                    loan_amount=amount
                )

                messages.success(
                    request,
                    'Loan application created successfully!'
                )

            except (ValueError, TypeError):
                messages.error(request, 'Enter a valid loan amount.')

        return redirect('loan_applications')

    applications = LoanApplication.objects.filter(
        staff=request.user
    ).select_related('lead').order_by('-applied_date')

    return render(request, 'loans/loan_applications.html', {
        'leads': assigned_leads,
        'applications': applications
    })


@login_required
def update_loan_status(request, application_id):

    application = get_object_or_404(
        LoanApplication,
        id=application_id,
        staff=request.user
    )

    if request.method == 'POST':

        status = request.POST.get('status')
        remarks = request.POST.get('remarks', '')

        allowed_statuses = [
            choice[0]
            for choice in LoanApplication.STATUS_CHOICES
        ]

        if status in allowed_statuses:
            application.status = status
            application.remarks = remarks
            application.save()

            messages.success(
                request,
                'Loan application updated successfully!'
            )
        else:
            messages.error(request, 'Invalid application status.')

    return redirect('loan_applications')
