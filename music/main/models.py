from django.db import models

# Create your models here.
class Genre(models.Model):
    name_en = models.CharField(max_length=500)
    name_ru = models.CharField(max_length=500)
    description = models.TextField()

