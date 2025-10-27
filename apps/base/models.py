# regions/models.py
from django.db import models

class Oblast(models.Model):
    title = models.CharField(max_length=200, unique=True)
    image = models.URLField(blank=True)  # либо ImageField + MEDIA настроить
    def __str__(self):
        return self.title

class Raion(models.Model):
    oblast = models.ForeignKey(Oblast, on_delete=models.CASCADE, related_name='raions')
    text = models.CharField(max_length=255)  # отображаемое имя района
    def __str__(self):
        return f"{self.text} ({self.oblast.title})"

class Aiyl(models.Model):   # айыл аймак (subdivision)
    raion = models.ForeignKey(Raion, on_delete=models.CASCADE, related_name='aiyls')
    subtext = models.CharField(max_length=255)  # название айыл аймака
    def __str__(self):
        return f"{self.subtext} ({self.raion.text})"

class Village(models.Model):
    aiyl = models.ForeignKey(Aiyl, on_delete=models.CASCADE, related_name='villages')
    aiyl_name = models.CharField(max_length=255)  # название села
    def __str__(self):
        return f"{self.aiyl_name} ({self.aiyl.subtext})"
