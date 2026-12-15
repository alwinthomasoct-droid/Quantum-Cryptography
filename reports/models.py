"""Database models for experiment reproducibility, tracking, and sample presets."""
from django.db import models


class ExperimentRecord(models.Model):
    PROTOCOL_CHOICES = [
        ('BB84', 'BB84 QKD'),
        ('B92', 'B92 QKD'),
        ('E91', 'E91 Entanglement QKD'),
        ('SECURITY', 'Eavesdropping vs Noise Comparison'),
        ('QRNG', 'Quantum Random Number Generator'),
        ('QBER_SWEEP', 'QBER Analytics Sweep'),
        ('NETWORK', 'Trusted-Node Network Relay'),
    ]

    protocol = models.CharField(max_length=20, choices=PROTOCOL_CHOICES, db_index=True)
    title = models.CharField(max_length=160)
    seed = models.BigIntegerField()
    engine_version = models.CharField(max_length=32, default='1.0.0')
    num_qubits = models.IntegerField(default=64)
    noise_prob = models.FloatField(default=0.0)
    eve_prob = models.FloatField(default=0.0)
    sifted_length = models.IntegerField(default=0)
    qber_pct = models.FloatField(default=0.0)
    final_key_bits = models.IntegerField(default=0)
    chsh_s = models.FloatField(null=True, blank=True)
    parameters_json = models.JSONField(default=dict)
    metrics_json = models.JSONField(default=dict)
    assumptions_json = models.JSONField(default=list)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.protocol}] {self.title} (QBER={self.qber_pct}%, seed={self.seed})"


class SampleConfiguration(models.Model):
    name = models.CharField(max_length=120)
    protocol = models.CharField(max_length=20)
    description = models.TextField()
    parameters_json = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.protocol}: {self.name}"
