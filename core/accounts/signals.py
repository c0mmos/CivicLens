from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import Group
from .models import Profile, User

@receiver(post_save, sender=Profile)
def assign_staff_group(sender, instance, created, **kwargs):
    staff_group = Group.objects.filter(name='staff').first()

    if staff_group:
        if instance.role != Profile.Role.CIVILIAN:
            instance.user.groups.add(staff_group)
        else:
            instance.user.group.remove(staff_group)

@receiver(post_save, sender=User)
def save_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)