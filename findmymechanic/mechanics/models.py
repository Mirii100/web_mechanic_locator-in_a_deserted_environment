from django.db import models

# Create your models here.
from django.db import models

class Mechanic(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    phone = models.CharField(max_length=15, blank=True)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
