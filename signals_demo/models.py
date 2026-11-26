from django.db import models


class Note(models.Model):
    text = models.CharField(max_length=100)

class AuditLog(models.Model):
    message = models.CharField(max_length=200)
