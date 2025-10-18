from django.db import models

class Message(models.Model):
    sender = models.CharField(max_length=50)  # 'user' or 'bot'
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender}: {self.text[:40]}"
