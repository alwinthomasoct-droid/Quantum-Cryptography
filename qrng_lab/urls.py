from django.urls import path
from . import views

app_name = 'qrng_lab'

urlpatterns = [
    path('', views.qrng_home, name='home'),
    path('api/generate/', views.api_qrng_generate, name='api_generate'),
]
