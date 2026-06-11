from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)

class Users(models.Model):
    name = models.CharField(max_length=100)

class AuditLog(models.Model):
    message = models.CharField(max_length=255)