from django.urls import path
from .views import cat_fact, save_fact, saved_facts, delete_fact

urlpatterns = [
    path('', cat_fact, name='cat-fact'),
    path('save/', save_fact, name='save-fact'),
    path('saved/', saved_facts, name='saved-facts'),
    path('delete/<int:id>/', delete_fact, name='delete-fact'),
    
]
