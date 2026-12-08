
from django.db import models
from django.conf import settings
from leads.models import Lead


class Bank(models.Model):

    name = models.CharField(max_length=150, unique=True)
    branch = models.CharField(max_length=150, blank=True)
    contact_number = models.CharField(max_length=15, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class LoanScheme(models.Model):

    bank = models.ForeignKey(
        Bank,
        on_delete=models.CASCADE,
        related_name='loan_schemes'
    )

    scheme_name = models.CharField(max_length=150)
    loan_type = models.CharField(max_length=100)

    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    minimum_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    maximum_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.scheme_name} - {self.bank.name}"


class LoanApplication(models.Model):

    STATUS_CHOICES = [
        ('APPLIED', 'Applied'),
        ('PROCESSING', 'Processing'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('DISBURSED', 'Disbursed'),
    ]

    lead = models.ForeignKey(
        Lead,
        on_delete=models.CASCADE,
        related_name='loan_applications'
    )

    staff = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='loan_applications'
    )

    bank_name = models.CharField(max_length=150)
    loan_type = models.CharField(max_length=100)

    loan_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='APPLIED'
    )

    remarks = models.TextField(blank=True)

    applied_date = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.lead.name} - {self.bank_name}"
