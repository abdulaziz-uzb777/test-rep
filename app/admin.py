from django.contrib import admin

from app.models import Lesson

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = 'lesson', 'time', 'end'
    
# Register your models here.
