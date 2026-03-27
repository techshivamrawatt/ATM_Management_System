from django.db import models

# Create your models here.
class accountOpening(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField(max_length=50)
    account_Number = models.CharField(max_length=15)
    pin = models.CharField(max_length=6, blank=True, null=True)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


class customerDetails(models.Model):
    name = models.CharField(max_length=50)
    accountNo = models.IntegerField()
    pin = models.IntegerField()