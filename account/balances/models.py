from django.db import models

# Create your models here.
from core.models import Account


class Balance(models.Model):
    user=models.OneToOneField(Account,on_delete=models.CASCADE,related_name='balance')
    amount=models.DecimalField(max_digits=12, decimal_places=2,default=0.00)

    def __str__(self):
        return f"{self.user.username} - {self.amount}"
    

class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('deposit', 'Deposit'),
        ('withdraw', 'Withdraw'),
        ('transfer', 'Transfer'),
    )

    user = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='transactions')
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    balance_after = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    reference_id = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.transaction_type} - {self.amount}"