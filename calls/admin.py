
from django.contrib import admin
from .models import Call


@admin.register(Call)
class CallAdmin(admin.ModelAdmin):

    list_display = (
        'lead',
        'staff',
        'call_status',
        'call_date',
    )

    list_filter = (
        'call_status',
        'call_date',
    )

    search_fields = (
        'lead__name',
        'staff__username',
        'remarks',
    )

    ordering = ('-call_date',)
