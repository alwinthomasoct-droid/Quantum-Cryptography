from django.urls import path
from . import views

app_name = 'secure_comm'

urlpatterns = [
    path('', views.secure_comm_home, name='home'),
    path('api/establish-and-encrypt/', views.api_establish_and_encrypt, name='api_encrypt'),
    path('api/decrypt/', views.api_decrypt, name='api_decrypt'),
]
