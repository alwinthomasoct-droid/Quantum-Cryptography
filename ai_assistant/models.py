from django.db import models


class AssistantTurn(models.Model):
    session_key = models.CharField(max_length=64, db_index=True)
    page_context = models.CharField(max_length=200, blank=True)
    user_message = models.TextField()
    assistant_reply = models.TextField()
    used_live_llm = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Turn ({self.page_context}): {self.user_message[:40]}"
