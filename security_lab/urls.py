from django.urls import path
from . import views

app_name = 'security_lab'

urlpatterns = [
    path('', views.security_lab_home, name='home'),
    path('api/compare/', views.api_security_compare, name='api_compare'),
]
