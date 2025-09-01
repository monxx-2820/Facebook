from django.shortcuts import render

# Create your views here.
from . import Form
from .models import StudentRegister
def register(request):
    if request.method == "POST":
        if request.POST.get("username") and request.POST.get("password") and request.POST.get("email") and request.POST.get("address"):
            stu = StudentRegister()
            stu.username = request.POST.get("username")
            stu.password = request.POST.get("password")
            stu.email = request.POST.get("email")
            stu.address = request.POST.get("address")
            stu.save()

    form = Form.RegisterForm()
    return render(request,"FormApp/register.html",context={'form':form})
