from django.db import models
from users.models import User
from shared.models import BaseModel


class Topic(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Word(BaseModel):

    class PartsOfSpeech(models.TextChoices):
        NOUN = 'N', 'Noun'
        VERB = 'VRB', 'Verb'
        ADJECTIVE = 'ADJ', 'Adjective'
        ADVERB = 'ADV', 'Adverb'
        PRONOUN = 'PRN', 'Pronoun'
        PREPOSITION = 'PRP', 'Preposition'
        CONJUNCTION = 'CNJ', 'Conjunction'


    word = models.CharField(max_length=255)
    translation = models.CharField(max_length=255)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='own_words')
    definition = models.TextField(null=True, blank=True)
    example = models.TextField(null=True, blank=True)
    lang_from = models.CharField(max_length=20, null=True, blank=True)
    lang_to = models.CharField(max_length=20, null=True, blank=True)
    part = models.CharField(max_length=3, choices=PartsOfSpeech, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.word}-{self.translation}"


class UserWord(BaseModel):

    class Status(models.TextChoices):
        NEW = 'N', 'New'
        PASSIVE = 'P', 'Passive'
        ACTIVE = 'A', 'Active'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='words')
    word = models.ForeignKey(Word, on_delete=models.CASCADE, related_name='active_users')
    status = models.CharField(max_length=1, choices=Status, default=Status.NEW)
    topics = models.ManyToManyField(Topic, related_name='words')