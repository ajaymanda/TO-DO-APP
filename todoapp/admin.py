from django.contrib import admin
from .models import task

class TaskAdmin(admin.ModelAdmin):
    list_display = ('task', 'is_complated', 'created_at','updated_at')
    search_fields = ('task',)

admin.site.register(task, TaskAdmin)