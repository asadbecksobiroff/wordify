from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Word, UserWord

@receiver(post_save, sender=Word)
def create_user_word(sender, instance, created, **kwargs):
    if created:
        user = instance.created_by 
        if user:
            UserWord.objects.create(
                user=user,
                word=instance
            )