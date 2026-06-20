from django.db import models
from decimal import Decimal


class Customer (models.Model):
    email = models.EmailField() 
    full_name = models.CharField(max_length=255, null=True, blank=True)

class Account(models.Model): 
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2) 
    account_number = models.CharField(max_length=12, unique=True) 


    def deposit(self, amount):
        self.balance += Decimal(str(amount))
        self.save()
        Transaction.objects.create(account=self, amount=amount, transaction_type='Deposit')


    def withdraw(self, amount):
        amount_decimal = Decimal(str(amount))
        if self.balance >= amount_decimal:
            self.balance -= amount_decimal
            self.save()
            Transaction.objects.create(account=self, amount=amount, transaction_type='Withdrawal')
            return True
        return False




class Transaction(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE) 
    amount = models.FloatField() 
    transaction_type = models.CharField(max_length=10) 
    created_at = models.DateTimeField(auto_now_add=True) 