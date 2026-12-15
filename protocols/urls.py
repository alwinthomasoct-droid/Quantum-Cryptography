from django.urls import path
from . import views

app_name = 'protocols'

urlpatterns = [
    path('', views.protocols_comparison, name='comparison'),
    path('bb84/', views.bb84_lab, name='bb84'),
    path('b92/', views.b92_lab, name='b92'),
    path('e91/', views.e91_lab, name='e91'),
    path('api/run-bb84/', views.api_run_bb84, name='api_run_bb84'),
    path('api/run-b92/', views.api_run_b92, name='api_run_b92'),
    path('api/run-e91/', views.api_run_e91, name='api_run_e91'),
]
