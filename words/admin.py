from django.contrib import admin
from .models import Word, UserWord

@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ('word', 'translation', 'created_by')
    search_fields = ('word', 'translation')

@admin.register(UserWord)
class UserWordAdmin(admin.ModelAdmin):
    list_display = ('user', 'word', 'status')