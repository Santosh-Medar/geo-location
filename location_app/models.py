from django.db import models
#from django.contrib.postgres.fields import JSONField  # If using PostgreSQL
# For SQLite support use:
from django.db.models import JSONField

class OfficeLocation(models.Model):
    name = models.CharField(max_length=255)
    boundary = models.JSONField(help_text="Store building boundary as list of [lon, lat] points")

    def __str__(self):
        return self.name
