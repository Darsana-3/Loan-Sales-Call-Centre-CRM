
from django.contrib import admin
from .models import LoanApplication, Bank, LoanScheme


@admin.register(Bank)
class BankAdmin(admin.ModelAdmin):
    list_display = ('name', 'branch', 'contact_number', 'email', 'is_active')
    search_fields = ('name', 'branch')
    list_filter = ('is_active',)


@admin.register(LoanScheme)
class LoanSchemeAdmin(admin.ModelAdmin):
    list_display = (
        'scheme_name',
        'bank',
        'loan_type',
        'interest_rate',
        'minimum_amount',
        'maximum_amount',
        'is_active'
    )
    list_filter = ('bank', 'loan_type', 'is_active')
    search_fields = ('scheme_name', 'bank__name')


@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'lead',
        'staff',
        'bank_name',
        'loan_type',
        'loan_amount',
        'status',
        'applied_date'
    )
    list_filter = ('status', 'bank_name', 'applied_date')
    search_fields = ('lead__name', 'bank_name')
    list_editable = ('status',)
