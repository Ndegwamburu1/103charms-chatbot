from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),      # homepage
    path('chat/', views.chat, name='chat'),   # chat POST endpoint
]
