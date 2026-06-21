from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    token_number = models.IntegerField(unique=True)
    status = models.CharField(max_length=20, default="waiting")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Token {self.token_number} - {self.name}"


class ClinicSettings(models.Model):
    avg_consultation_time = models.IntegerField(default=5)

    def __str__(self):
        return f"{self.avg_consultation_time} min"