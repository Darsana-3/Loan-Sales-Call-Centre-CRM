
from django.db import models
from django.conf import settings
from leads.models import Lead


class Call(models.Model):

    CALL_STATUS_CHOICES = [
        ('ANSWERED', 'Answered'),
        ('NOT_ANSWERED', 'Not Answered'),
        ('BUSY', 'Busy'),
        ('SWITCHED_OFF', 'Switched Off'),
    ]

    lead = models.ForeignKey(
        Lead,
        on_delete=models.CASCADE,
        related_name='calls'
    )

    staff = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='calls'
    )

    call_status = models.CharField(
        max_length=20,
        choices=CALL_STATUS_CHOICES
    )

    remarks = models.TextField(blank=True)

    call_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.lead.name} - {self.call_status}"
