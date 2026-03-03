
# Create your models here.
from django.db import models
from users.models import CustomUser

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('BUY', 'Buy'),
        ('SELL', 'Sell'),
        ('TRANSFER', 'Transfer'),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    crypto_name = models.CharField(max_length=50)
    amount = models.FloatField()
    price_usd = models.FloatField()
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    target_user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='received_transactions', null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} {self.transaction_type} {self.crypto_name}"