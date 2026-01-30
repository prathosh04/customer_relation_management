from django.shortcuts import render,HttpResponse, redirect,HttpResponseRedirect, get_object_or_404
from django.contrib.auth import logout, authenticate, login
from django.contrib import messages
from .models import Customer, CallEntry
from .forms import CustomerForm, CallEntryForm, UpdateCustomerForm, CustomerSearchForm
from datetime import datetime ,timedelta
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm 
from .forms import RegistrationForm
from django.contrib.auth import login as auth_login
from .models import UserProfile

def home(request):
    return render(request, 'home.html')

 
def contact(request):
    return render(request, 'contact.html')
 
def login(request):
     return render(request, 'mainpage.html')


def register(request):
    if request.method == 'POST':
        user_form = RegistrationForm(request.POST)

        if user_form.is_valid():
            user = user_form.save()
            user.set_password(user.password)
            user.save()

            # Log the user in after registration
            authenticated_user = authenticate(username=user_form.cleaned_data['username'], password=user_form.cleaned_data['password'])
            login(request)

            return redirect('login')  # Redirect to your desired page after registration

    else:
        user_form = RegistrationForm()

    return render(request, 'register.html', {'user_form': user_form})

def logout(request):
    return render(request, 'home.html')

def mainpage(request):
    return render(request, 'mainpage.html')

def addcustomers(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Customer added successfully!')
            return redirect('addcustomers')
        else:
            messages.error(request, 'Invalid form submission. Please check the data.')
    else:
        form = CustomerForm()

    return render(request, 'addcustomers.html', {'form': form})

def viewcustomers(request):
    customers = Customer.objects.all()
    search_form = CustomerSearchForm(request.GET)

    if search_form.is_valid():
        cust_id = search_form.cleaned_data.get('cust_id')
        if cust_id:
            customers = Customer.objects.filter(cust_id__icontains=cust_id)

    context = {'customers': customers, 'search_form': search_form}
    return render(request, 'viewcustomers.html', context)

def updatecustomer(request, customer_id):
    customer = get_object_or_404(Customer, pk=customer_id)

    if request.method == 'POST':
        form = UpdateCustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('viewcustomers')
        else:
            print(form.errors)
    else:
        form = UpdateCustomerForm(instance=customer)

    return render(request, 'updatecustomer.html', {'form': form, 'customer': customer})

def callentry(request):
    if request.method == 'POST':
        form = CallEntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('callentry')

    else:
        form = CallEntryForm()

    return render(request, 'callentry.html', {'form': form})

def viewcalls(request):
    today = datetime.now().date()
    current_day_calls = CallEntry.objects.filter(date__date=today)
    phone_number = request.GET.get('phone_number', None)
    
    if phone_number:
        call_entries = CallEntry.objects.filter(phone=phone_number)
    else:
        call_entries = CallEntry.objects.all()

    return render(request, 'viewcalls.html', {'callentries': call_entries})

