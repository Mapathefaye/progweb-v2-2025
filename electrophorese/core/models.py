from django.db import models
from django.contrib.auth.models import User
class Sequence(models.Model):
    name = models.CharField(max_length=255)
    length = models.PositiveIntegerField()
    file = models.FileField(upload_to='sequences/')

    def __str__(self):
        return f"{self.name} ({self.length} bp)"

class Enzyme(models.Model):
    name = models.CharField(max_length=100, unique=True)
    pattern = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    sequence = models.ForeignKey(Sequence, on_delete=models.CASCADE)
    enzyme = models.ForeignKey(Enzyme, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    result_image = models.ImageField(upload_to='results/', null=True, blank=True)
    digestion_result = models.JSONField(null=True, blank=True)  # stocke la liste des longueurs
    def __str__(self):
        return f"Tâche #{self.id} - {self.sequence.name}"
