from django.contrib import admin
from .models import Task
# Register your models here.

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title','priority','completed')
    list_filter = ('completed','priority')
    search_fields = ('title','description')

