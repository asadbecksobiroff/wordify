from django.contrib import admin
from .models import Classroom, ClassroomMember, Lesson

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'name', 'is_active')
    search_fields = ('teacher', 'name')

@admin.register(ClassroomMember)
class ClassroomMemberAdmin(admin.ModelAdmin):
    list_display = ('classroom', 'member', 'role')

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('classroom', 'name', 'is_active')
    search_fields = ('classroom', 'name')