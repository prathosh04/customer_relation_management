# forms.py
from django import forms
from .models import Customer, CallEntry
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name','email','password']

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['cust_name', 'cust_id', 'phone', 'address', 'cust_category']

class UpdateCustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['cust_name', 'phone', 'address', 'cust_category']

class CustomerSearchForm(forms.Form):
    cust_id = forms.CharField(label='Customer ID', max_length=10, required=False)

class CallEntryForm(forms.ModelForm):
    class Meta:
        model = CallEntry
        fields = ['cust', 'product', 'call_type', 'phone', 'remarks']
