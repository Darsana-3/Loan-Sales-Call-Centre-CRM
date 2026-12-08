
from django.contrib import admin
from .models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'phone',
        'loan_type',
        'loan_amount',
        'status',
        'assigned_to',
        'created_at',
    )

    list_filter = ('status', 'loan_type', 'created_at')

    search_fields = ('name', 'phone', 'email')

    list_editable = ('status', 'assigned_to')

    ordering = ('-created_at',)
