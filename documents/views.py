
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import FileResponse
from django.contrib import messages
from django.core.exceptions import ValidationError
from pathlib import Path

from .models import Document
from leads.models import Lead


@login_required
def documents_page(request):
    assigned_leads = Lead.objects.filter(assigned_to=request.user)

    if request.method == 'POST':
        lead_id = request.POST.get('lead')
        document_type = request.POST.get('document_type')
        uploaded_file = request.FILES.get('file')

        lead = get_object_or_404(assigned_leads, id=lead_id)

        allowed_types = [choice[0] for choice in Document.DOCUMENT_TYPES]
        allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']

        if document_type not in allowed_types:
            messages.error(request, 'Invalid document type.')

        elif not uploaded_file:
            messages.error(request, 'Please select a document.')

        elif Path(uploaded_file.name).suffix.lower() not in allowed_extensions:
            messages.error(request, 'Only PDF, JPG and PNG files are allowed.')

        elif uploaded_file.size > 5 * 1024 * 1024:
            messages.error(request, 'File size must be below 5 MB.')

        else:
            Document.objects.create(
                lead=lead,
                uploaded_by=request.user,
                document_type=document_type,
                file=uploaded_file
            )
            messages.success(request, 'Document uploaded successfully!')

        return redirect('documents_page')

    documents = Document.objects.filter(
        lead__assigned_to=request.user
    ).select_related('lead').order_by('-uploaded_at')

    return render(request, 'documents/documents.html', {
        'leads': assigned_leads,
        'documents': documents
    })


@login_required
def view_document(request, document_id):
    document = get_object_or_404(
        Document,
        id=document_id,
        lead__assigned_to=request.user
    )

    return FileResponse(
        document.file.open('rb'),
        as_attachment=False,
        filename=Path(document.file.name).name
    )


@login_required
@require_POST
def update_document_status(request, document_id):
    document = get_object_or_404(
        Document,
        id=document_id,
        lead__assigned_to=request.user
    )

    status = request.POST.get('status')

    if status in ['PENDING', 'VERIFIED', 'REJECTED']:
        document.status = status
        document.save()
        messages.success(request, 'Document status updated!')
    else:
        messages.error(request, 'Invalid document status.')

    return redirect('documents_page')
