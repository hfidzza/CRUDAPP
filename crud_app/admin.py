from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    # Menampilkan kolom daftar Tasks
    list_display = ('title', 'is_done', 'created_at', 'updated_at')

    # Memungkinkan filter cepat
    list_filter = ('is_done',)

    # Memungkinkan pencarian
    search_fields = ['title']

# Register your models here.
admin.site.register(Task, TaskAdmin)
