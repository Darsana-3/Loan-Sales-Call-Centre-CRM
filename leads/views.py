
import csv
import io

from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.utils import timezone

from .models import Lead

User = get_user_model()

@login_required
def my_leads(request):

    leads = Lead.objects.filter(
        assigned_to=request.user
    ).order_by('-created_at')

    return render(request, 'leads/my_leads.html', {
        'leads': leads
    })

@login_required
def update_lead(request, lead_id):

    lead = get_object_or_404(
        Lead,
        id=lead_id,
        assigned_to=request.user
    )

    if request.method == 'POST':

        lead.status = request.POST.get('status')
        lead.remarks = request.POST.get('remarks', '')

        follow_up_date = request.POST.get('follow_up_date')
        lead.follow_up_date = follow_up_date or None

        lead.save()

        messages.success(request, 'Lead updated successfully!')

        return redirect('my_leads')

    return render(request, 'leads/update_lead.html', {
        'lead': lead
    })

@login_required
def follow_ups(request):

    today = timezone.localdate()

    leads = Lead.objects.filter(
        assigned_to=request.user,
        follow_up_date__isnull=False
    ).order_by('follow_up_date')

    return render(request, 'leads/follow_ups.html', {
        'leads': leads,
        'today': today
    })

@login_required
def bulk_upload_leads(request):

    if request.user.role != 'ADMIN':
        return redirect('staff_dashboard')

    if request.method == 'POST':

        csv_file = request.FILES.get('csv_file')

        if not csv_file or not csv_file.name.lower().endswith('.csv'):
            messages.error(request, 'Please upload a valid CSV file.')
            return redirect('bulk_upload_leads')

        if csv_file.size > 5 * 1024 * 1024:
            messages.error(request, 'File size must be below 5 MB.')
            return redirect('bulk_upload_leads')

        try:
            content = csv_file.read().decode('utf-8-sig')
            reader = csv.DictReader(io.StringIO(content))

            required_columns = {'name', 'phone', 'loan_type'}

            if not reader.fieldnames or not required_columns.issubset(
                set(reader.fieldnames)
            ):
                messages.error(
                    request,
                    'CSV must contain name, phone and loan_type columns.'
                )
                return redirect('bulk_upload_leads')

            created_count = 0
            skipped_count = 0

            for row in reader:

                name = (row.get('name') or '').strip()
                phone = (row.get('phone') or '').strip()
                loan_type = (row.get('loan_type') or '').strip()

                if not name or not phone or not loan_type:
                    skipped_count += 1
                    continue

                amount_value = (row.get('loan_amount') or '').strip()
                loan_amount = None

                if amount_value:
                    try:
                        loan_amount = Decimal(amount_value)

                        if loan_amount <= 0:
                            skipped_count += 1
                            continue

                    except InvalidOperation:
                        skipped_count += 1
                        continue

                username = (row.get('assigned_to') or '').strip()

                assigned_to = None

                if username:
                    assigned_to = User.objects.filter(
                        username=username,
                        role='STAFF'
                    ).first()

                Lead.objects.create(
                    name=name,
                    phone=phone,
                    email=(row.get('email') or '').strip(),
                    city=(row.get('city') or '').strip(),
                    loan_type=loan_type,
                    loan_amount=loan_amount,
                    assigned_to=assigned_to,
                    created_by=request.user,
                    status='ASSIGNED' if assigned_to else 'NEW'
                )

                created_count += 1

            messages.success(
                request,
                f'{created_count} leads uploaded successfully. '
                f'{skipped_count} rows skipped.'
            )

        except (UnicodeDecodeError, csv.Error):
            messages.error(request, 'Invalid CSV file format.')

        except Exception:
            messages.error(request, 'Upload failed. Please check the CSV data.')

        return redirect('bulk_upload_leads')

    return render(request, 'leads/bulk_upload.html')