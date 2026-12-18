from django.utils import timezone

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

class TransactionType(models.TextChoices):
    INCOME = 'income', 'Ingreso'
    EXPENSE = 'expense', 'Gasto'

class Transaction(models.Model):
    type = models.CharField(max_length=20, choices=TransactionType.choices)
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    description = models.TextField(blank=True, default='')
    date = models.DateField(default=timezone.localdate)
    created_at = models.DateTimeField(auto_now_add=True)
    account = models.ForeignKey(Account, on_delete=models.PROTECT, related_name='transactions')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='transactions')

    class Meta:
        verbose_name = 'Transaction'
        verbose_name_plural = 'Transactions'
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.amount} - {self.account} - {self.get_type_display()} - {self.date}"