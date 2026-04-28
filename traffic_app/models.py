from django.db import models

# Create your models here.


class Intersection(models.Model):
    name = models.CharField(max_length=100)

class Approach(models.Model):
    STATE_CHOICES = [
        ('RED', 'Red'),
        ('YELLOW', 'Yellow'),
        ('GREEN', 'Green'),
    ]

    intersection = models.ForeignKey(Intersection, on_delete=models.CASCADE, related_name='approaches')
    name = models.CharField(max_length=100)
    current_state = models.CharField(max_length=6, choices=STATE_CHOICES, default='RED')
    is_emergency_override = models.BooleanField(default=False)

class Vehicle(models.Model):
    vehicle_type = models.CharField(max_length=20)
    current_approach = models.ForeignKey(Approach, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)