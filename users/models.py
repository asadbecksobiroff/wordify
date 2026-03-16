import random
import uuid

from django.core.validators import FileExtensionValidator
from django.db import models
from django.contrib.auth.models import AbstractUser

from shared.models import BaseModel

class User(AbstractUser, BaseModel):
    class UserRoles(models.TextChoices):
        STUDENT = 'ST', 'Student'
        ASSISTANT = 'AS', 'Assistant'
        TEACHER = 'TE', 'Teacher'
        MANAGER = 'MA', 'Manager'
        ADMIN = 'AD', 'Admin'

   
    role = models.CharField(
        max_length=2,
        choices=UserRoles.choices,
        default=UserRoles.STUDENT,
    )
    email = models.EmailField(unique=True, null=False)
    photo = models.ImageField(upload_to='user_photos/', null=True, blank=True,
                              validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'heic', 'heif'])])

    def __str__(self):
        return self.username

    @property
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"


    def check_email(self):
        if self.email:
            normalize_email = self.email.lower()
            self.email = normalize_email

    def check_username(self):
        if not self.username:
            temp_username = f"wordify-{uuid.uuid4().__str__().split('-')[-1]}"
            while User.objects.filter(username=temp_username).exists():
                temp_username = f"{temp_username}{random.randint(0, 9)}"
            self.username = temp_username

    def check_pass(self):
        if not self.password:
            temp_password = f"password-{uuid.uuid4().__str__().split('-')[-1]}"
            self.set_password(temp_password)

  

    def clean(self):
        self.check_email()
        self.check_username()
        self.check_pass()

    def save(self, *args, **kwargs):
        self.clean()
        super(User, self).save(*args, **kwargs)