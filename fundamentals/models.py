from django.db import models


class QuizAttempt(models.Model):
    session_key = models.CharField(max_length=64, db_index=True)
    module_slug = models.CharField(max_length=64, db_index=True)
    score = models.IntegerField(default=0)
    total_questions = models.IntegerField(default=0)
    completed_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('session_key', 'module_slug')

    def __str__(self):
        return f"{self.module_slug}: {self.score}/{self.total_questions}"
