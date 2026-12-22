from django.db import models

# Create your models here.

class Zaid(models.Model):
    name = models.CharField(max_length=150)
    zaid_image = models.TextField()
    is_public = models.BooleanField(default = True)

    