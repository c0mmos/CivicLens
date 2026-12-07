from django.db import models

# Create your models here.
class Report(models.Model):

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        IN_PROGRESS = "in_progress", "In Progress"
        RESOLVED = "resolved", "Resolved"
        REJECTED = "rejected", "Rejected"
        CLOSED = "closed", "Closed"

    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True)
    created_by = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    latitude = models.DecimalField(max_digits=8, decimal_places=3)
    longitude = models.DecimalField(max_digits=8, decimal_places=3)
    image = models.ImageField(default='media/default.png')
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Category(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()

class Vote(models.Model):
    user = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    report = models.ForeignKey('Report', on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)

class ReportUpdate(models.Model):
    report = models.ForeignKey('Report', on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=Report.Status.choices)
    description = models.TextField()
    created_by = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)