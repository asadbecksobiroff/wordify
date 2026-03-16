from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Classroom, ClassroomMember
from users.models import User

@receiver(post_save, sender=Classroom)
def create_classroom_member(sender, instance, created, **kwargs):
    if created:
        teacher = instance.teacher
        if teacher:
            ClassroomMember.objects.create(
                classroom=instance,
                member=teacher,
                role=User.UserRoles.TEACHER
            )