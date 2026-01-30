from django.contrib import admin
from django.urls import path, include
from . import views 
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('contact/', views.contact, name="contact"),
    path('login/', views.login, name="login"),
    path('logout/',  LogoutView.as_view(), name="logout"),
    path('register/', views.register, name="register"),

    path('account/login/', views.mainpage, name='mainpage'),
    path('addcustomers/', views.addcustomers, name="addcustomers"),
    path('updatecustomer/<int:customer_id>/', views.updatecustomer, name="updatecustomer"),
    path('viewcustomers/', views.viewcustomers, name="viewcustomers"),
    path('callentry/', views.callentry, name="callentry"),
    path('viewcalls/',views.viewcalls, name="viewcalls"),
]