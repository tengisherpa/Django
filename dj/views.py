from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    people = [
    {
        "name": "Ram","age": 20,"address": "Kathmandu","phone": "9800000001"
    },
    {
        "name": "Sita","age": 22,"address": "Pokhara","phone": "9800000002"
    },
    {
        "name": "Hari","age": 19,"address": "Lalitpur","phone": "9800000003"
    },
      {
        "name": "Hari","age": 19,"address": "Lalitpur","phone": "9800000003"
    }
    
] 
    context={
    "title":"Homepage",
    "body":"welcome to homepage",
    "people": people
}
    return render(request,'home.html',context)

def aboutus(request):
    members = [
    {
        "name": "Ram Sharma",
        "age": 28,
        "post": "Manager",
        "address": "Kathmandu",
        "phone": "9800000001"
    },
    {
        "name": "Sita Thapa",
        "age": 25,
        "post": "Developer",
        "address": "Pokhara",
        "phone": "9800000002"
    },
    {
        "name": "Hari KC",
        "age": 30,
        "post": "Accountant",
        "address": "Lalitpur",
        "phone": "9800000003"
    },
    {
        "name": "Gita Rai",
        "age": 27,
        "post": "Designer",
        "address": "Bhaktapur",
        "phone": "9800000004"
    }
]
    context={
    "title":"AboutUs Page",
    "body":"welcome to About Us page",
    "members": members
    }
    return render(request,'aboutus.html',context)
  
def contact(request):
    company = [
    {
        "office": "KCAD Office",
        "address": "New Baneshwor, Kathmandu",
        "branch": "Pokhara Branch",
        "phone": "9801234567"
    },

    {
        "office": "ABC Tech",
        "address": "Putalisadak, Kathmandu",
        "branch": "Butwal Branch",
        "phone": "9812345678"
    },

    {
        "office": "Future IT",
        "address": "Lalitpur, Nepal",
        "branch": "Chitwan Branch",
        "phone": "9823456789"
    }
]
    context={
    "title":"ContactUs Page",
    "body":"welcome to Contact Us page",
    "company": company
    }
    return render(request,'contact.html',context)
