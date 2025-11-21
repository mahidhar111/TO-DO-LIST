from django.db import models

# Create your models here.
class taskregister(models.Model):
    Topic=models.TextField(max_length=255)
    Description=models.TextField(max_length=500)
    
    def __str__(self):
        return self.Topic