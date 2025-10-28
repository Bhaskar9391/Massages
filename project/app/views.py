from django.shortcuts import render,redirect
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.models import User


# Create your views here.

def notification(request):
    messages.success(request,'msg added')
    return render(request,'msg.html')

def addstudent(request):
    messages.success(request,'msg added successfully')
    return render(render,'addstudent.html')

def userlist(requset):
    obj=User.objects.create_user(username="srina",first_name="uppu",last_name="srineeee",password="srinna34")
    return HttpResponse("successfully update")

def userform(request):
    if request.method=='POST':
        username=request.POST['username']
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        email=request.POST['email']
        user=User.objects.create_user(username=username,first_name=first_name,last_name=last_name,email=email)
        user.save()
        
    return render(request,'form.html')

def GetUser(request):
    records = User.objects.all()
    return render(request,'getUser.html',{'records':records})

def getrecords(request,id):
    record = User.objects.get(id=id)
    print(record)
    return render(request,'getrecords.html',{'record':record})

from django.contrib.auth import authenticate,login
def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username = username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,'login success')
            return redirect('getuser')
        messages.error(request,'invaild Credentils,Try Again') 
        return render(request,'signin.html')
    return render (request,'signin.html')


