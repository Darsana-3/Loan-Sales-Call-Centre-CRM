
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Call
from leads.models import Lead


@login_required
def record_call(request, lead_id):

    lead = get_object_or_404(
        Lead,
        id=lead_id,
        assigned_to=request.user
    )

    if request.method == 'POST':

        call_status = request.POST.get('call_status')
        remarks = request.POST.get('remarks', '')

        Call.objects.create(
            lead=lead,
            staff=request.user,
            call_status=call_status,
            remarks=remarks
        )

        messages.success(request, 'Call recorded successfully!')

        return redirect('my_leads')

    return render(request, 'calls/record_call.html', {
        'lead': lead
    })


@login_required
def my_calls(request):

    calls = Call.objects.filter(
        staff=request.user
    ).select_related('lead').order_by('-call_date')

    return render(request, 'calls/my_calls.html', {
        'calls': calls
    })
