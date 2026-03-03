

# Create your models here.
from django.db import models
from users.models import CustomUser

class Wallet(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    balance_usd = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.user.username} - ${self.balance_usd}"