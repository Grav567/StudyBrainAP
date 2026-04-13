from django.contrib import admin
from .models import Teacher
# Register your models here.

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'subject', 'created_at']
    list_display_links = ['id', 'user']
    search_fields = ['user__username', 'user__last_name', 'subject']