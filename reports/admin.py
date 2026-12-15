from django.contrib import admin
from .models import ExperimentRecord, SampleConfiguration


@admin.register(ExperimentRecord)
class ExperimentRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'protocol', 'title', 'num_qubits', 'qber_pct', 'final_key_bits', 'seed', 'created_at')
    list_filter = ('protocol', 'created_at')
    search_fields = ('title', 'notes')


@admin.register(SampleConfiguration)
class SampleConfigurationAdmin(admin.ModelAdmin):
    list_display = ('name', 'protocol', 'created_at')
