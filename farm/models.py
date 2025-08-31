from django.db import models

# Create your models here.

class Cattle(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    breed = models.CharField(max_length=100)
    health_status = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.breed})"
