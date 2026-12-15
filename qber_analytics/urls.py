from django.urls import path
from . import views

app_name = 'qber_analytics'

urlpatterns = [
    path('', views.qber_home, name='home'),
    path('api/analyze/', views.api_qber_analyze, name='api_analyze'),
]
