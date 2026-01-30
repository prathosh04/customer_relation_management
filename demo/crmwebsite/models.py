# cmr/models.py

from django.db import models


class UserProfile(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.user.username


class Customer(models.Model):
    CUSTOMER_CATEGORIES = [
        ('New', 'New'),
        ('Existing', 'Existing'),
        ('Frequent', 'Frequent'),
        ('Prime', 'Prime'),
    ]

    cust_name = models.CharField(max_length=100)
    cust_id = models.CharField(max_length=10, unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    cust_category = models.CharField(max_length=20, choices=CUSTOMER_CATEGORIES)

    def _str_(self):
        return self.cust_name

class CallEntry(models.Model):
    CALL_TYPES = [
        ('Sales', 'Sales'),
        ('Followup', 'Followup'),
        ('Service', 'Service'),
    ]

    cust = models.CharField(max_length=100)
    product = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    call_type = models.CharField(max_length=20, choices=CALL_TYPES)
    remarks = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.cust.cust_name} - {self.product} - {self.get_call_type_display()}"