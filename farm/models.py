from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Cattle(models.Model):
    HEALTH_CHOICES = [
        ('Excellent', 'Excellent'),
        ('Good', 'Good'),
        ('Fair', 'Fair'),
        ('Poor', 'Poor'),
        ('Critical', 'Critical'),
    ]
    
    name = models.CharField(max_length=100)
    age = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(30)]
    )
    breed = models.CharField(max_length=100)
    health_status = models.CharField(max_length=20, choices=HEALTH_CHOICES)
    weight = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.breed})"
    
    def get_health_status_class(self):
        status_classes = {
            'Excellent': 'health-excellent',
            'Good': 'health-good',
            'Fair': 'health-fair',
            'Poor': 'health-poor',
            'Critical': 'health-critical',
        }
        return status_classes.get(self.health_status, '')