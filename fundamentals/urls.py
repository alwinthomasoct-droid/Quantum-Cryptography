from django.urls import path
from . import views

app_name = 'fundamentals'

urlpatterns = [
    path('', views.curriculum_index, name='index'),
    path('module/<slug:slug>/', views.lesson_detail, name='module'),
    path('api/bloch/', views.api_bloch_state, name='api_bloch'),
    path('api/measure/', views.api_measure_state, name='api_measure'),
    path('api/polarization/', views.api_polarization, name='api_polarization'),
    path('api/no-cloning/', views.api_no_cloning, name='api_no_cloning'),
    path('api/quiz-submit/', views.api_quiz_submit, name='api_quiz_submit'),
]
