from django.contrib import admin
from todo.models import Kaam

# Register your models here.
@admin.register(Kaam)
class KaamAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'description', 'completed']
    