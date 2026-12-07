from django.db import models

# Create your models here.
class Message(models.Model):
    sender = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    receiver = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)