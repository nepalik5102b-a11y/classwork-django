from django.shortcuts import render
from .models import Product
from .models import Form
from django.http import HttpResponse
# Create your views here.
def home(request):
    return render(request,'home.html')
def card(request):
    data=Product.objects.all()
    return render(request,'card.html',{'data':data})
def form(request):
    if request.method=='POST':
        data=request.POST
        name=data['name']
        age=data['age']
        email=data['email']
        message=data['message']

        user=Form(name=name,age=age,email=email,message=message)
        user.save()
        return HttpResponse('form is submitted')
   
    
    return render(request,'form.html',)

def show(request):
    info=Form.objects.exclude('name')
    return render(request,'show.html',{'Form':info})