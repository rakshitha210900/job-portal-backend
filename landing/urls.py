from django.urls import path
from .views import choice_list

urlpatterns = [
    path('choices/',choice_list),
]