from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, default='')

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

class AccountType(models.TextChoices):
    SAVINGS = 'savings', 'Ahorros'
    CREDIT_CARD = 'credit_card', 'Tarjeta de Crédito'
    DIGITAL_WALLET = 'digital_wallet', 'Billetera Digital'
    CASH = 'cash', 'Efectivo'

class Account(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=AccountType.choices)
    initial_balance = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Account'
        verbose_name_plural = 'Accounts'

    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"