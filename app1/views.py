from django.shortcuts import render
from django.http import HttpResponse
from .models import student

# Create your views here.


def firstfac(request):
   
    return HttpResponse("Welcome to HEllo World")


def secondfac(request):
     html= "<h1>My Name is Krishna</h1>"
     return HttpResponse(html)



def third(request):
     return render(request, 'home.html')



def student_form(request):
     if request.method=="POST":
          name=request.POST.get("name")
          email=request.POST.get('email')
          age=request.POST.get('age')

          student.objects.create(name=name,email=email,age=age)

     return render(request,'index.html')


