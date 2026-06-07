from django.urls import path
from .views import register, login, chat_page, user_list

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('chat/', chat_page),
    path('users/', user_list),
]