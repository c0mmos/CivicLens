from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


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
    latitude = models.DecimalField(max_digits=8, decimal_places=6, validators=[MinValueValidator(-90), MaxValueValidator(90)])
    longitude = models.DecimalField(max_digits=8, decimal_places=6, validators=[MinValueValidator(-180), MaxValueValidator(180)])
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
    created_by = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    report = models.ForeignKey('Report', on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)

class ReportUpdate(models.Model):
    report = models.ForeignKey('Report', on_delete=models.CASCADE)
    old_status = models.CharField(max_length=20, default=Report.Status.PENDING)
    new_status = models.CharField(max_length=20, default=Report.Status.APPROVED)
    description = models.TextField()
    created_by = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)