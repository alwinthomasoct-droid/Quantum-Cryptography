from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.cover_page, name='cover'),
    path('lab/', views.home_hub, name='home'),
    path('architecture/', views.architecture_diagrams, name='architecture'),
    path('intrino/', views.intrino_showcase, name='intrino'),
    path('api/session-progress/', views.session_progress_api, name='session_progress_api'),
]
