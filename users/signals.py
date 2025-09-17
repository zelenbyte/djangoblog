from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """
    Automatically create or update the Profile whenever a User is saved.
    - If the user is newly created, a Profile is created.
    - Otherwise, the existing profile is saved to apply any changes.
    """
    if created:
        Profile.objects.create(user=instance)
    else:
        instance.profile.save()
