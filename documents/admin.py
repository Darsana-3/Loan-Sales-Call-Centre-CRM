
from django.contrib import admin
from .models import Document


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):

    list_display = (
        'lead',
        'document_type',
        'uploaded_by',
        'status',
        'uploaded_at',
    )

    list_filter = (
        'status',
        'document_type',
        'uploaded_at',
    )

    search_fields = (
        'lead__name',
        'lead__phone',
    )

    list_editable = (
        'status',
    )

    ordering = ('-uploaded_at',)
