from django.urls import path
from . import views

app_name = 'network_lab'

urlpatterns = [
    path('', views.network_lab_home, name='home'),
    path('api/simulate/', views.api_network_simulate, name='api_simulate'),
]
