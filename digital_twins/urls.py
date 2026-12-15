from django.urls import path
from . import views

app_name = 'digital_twins'

urlpatterns = [
    path('', views.twins_index, name='index'),
    path('api/simulate/', views.api_twin_simulate, name='api_simulate'),
    path('<slug:slug>/', views.twin_detail, name='detail'),
]
