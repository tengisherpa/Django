from django.urls import path
from .views import home,aboutus,contact

urlpatterns = [
    path('home',home),
    path('aboutus',aboutus),
    path('contact',contact)
]

