from django.db import models
from users.models import User
from words.models import Word
from shared.models import BaseModel

class Classroom(BaseModel):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='own_classrooms')
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    invite_code = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.teacher} - {self.name}"

class ClassroomMember(BaseModel):
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='members')
    member = models.ForeignKey(User, on_delete=models.CASCADE, related_name='classrooms')
    role = models.CharField(max_length=3, choices=User.UserRoles, default=User.UserRoles.STUDENT)

    def __str__(self):
        return f"{self.classroom}: {self.member}"
    

class Lesson(BaseModel):
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='lessons')
    name = models.CharField(max_length=255)
    comment = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    words = models.ManyToManyField(
        Word,
        related_name='lessons'
    )
    
    def __str__(self):
        return f"{self.classroom}: {self.name} lesson"