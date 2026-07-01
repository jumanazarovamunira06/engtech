from django.db import models

# Create your models here.
from django.db import models


class SpeakingStage(models.Model):
    number = models.IntegerField()
    name = models.CharField(max_length=100)
    description = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Stage {self.number} - {self.name}"
    
    
    