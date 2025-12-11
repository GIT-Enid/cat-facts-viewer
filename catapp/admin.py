from django.contrib import admin
from .models import CatFact

@admin.register(CatFact)
class CatFactAdmin(admin.ModelAdmin):
    list_display = ('id', 'fact', 'created_at')  
    ordering = ('-created_at',)  