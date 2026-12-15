from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.reports_dashboard, name='dashboard'),
    path('compare/', views.compare_experiments, name='compare'),
    path('export/csv/', views.export_csv, name='export_csv'),
    path('export/pdf/<int:record_id>/', views.export_pdf, name='export_pdf'),
    path('api/save/', views.save_experiment_api, name='save_api'),
    path('api/samples/', views.load_sample_configs_api, name='samples_api'),
]
