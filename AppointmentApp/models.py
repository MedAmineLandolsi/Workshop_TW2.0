from django.utils import timezone
from django.db import models

# Create your models here.
class appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'
    id = models.AutoField(primary_key=True)
    reason = models.CharField(max_length=100)
    prescription = models.FilePathField(path="/path/to/prescriptions", match=".*\.pdf$", recursive=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.IntegerField(default=30)
    appointment_date = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctor = models.ForeignKey(
        'AccountApp.doctor', on_delete=models.CASCADE, related_name='appointments'
    )
    patient = models.ForeignKey(
        'AccountApp.patient', on_delete=models.CASCADE, related_name='appointments'
    )
 
    
    
    