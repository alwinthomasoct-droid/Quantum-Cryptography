"""Root URL configuration for Quantum Secure Communication Lab."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('learn/', include('fundamentals.urls')),
    path('digital-twins/', include('digital_twins.urls')),
    path('protocols/', include('protocols.urls')),
    path('security/', include('security_lab.urls')),
    path('qrng/', include('qrng_lab.urls')),
    path('qber-analytics/', include('qber_analytics.urls')),
    path('secure-comm/', include('secure_comm.urls')),
    path('network/', include('network_lab.urls')),
    path('assistant/', include('ai_assistant.urls')),
    path('reports/', include('reports.urls')),
]
