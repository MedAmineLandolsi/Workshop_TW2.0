from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError

phone_validator = RegexValidator(r'^\d{8}$', "Le numéro doit contenir exactement 8 chiffres.")
def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui.")
class User(AbstractUser):
    pass

# Create your models here.
class Specialty(models.Model):
    name = models.CharField(max_length=100)
    id = models.AutoField(primary_key=True)

class doctor(User):
    license_number = models.CharField(
        max_length=6, unique=True, validators=[MinLengthValidator(6)]
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    specialties = models.ManyToManyField(Specialty, related_name='doctors')
class patient(User):
    phone_number = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_past_date])
    national_id = models.CharField(max_length=8, unique=True) 
    



    