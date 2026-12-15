from django.urls import path
from . import views

app_name = 'ai_assistant'

urlpatterns = [
    path('', views.assistant_page, name='home'),
    path('api/chat/', views.api_chat, name='api_chat'),
    path('api/history/', views.api_history, name='api_history'),
]
