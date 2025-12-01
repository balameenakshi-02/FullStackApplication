from django.shortcuts import render

# Create your views here.
"""
from django.http import HttpResponse
def home(request):
    return HttpResponse("<h1>welcome</h1>")
"""
import json
from .models import Register
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

@csrf_exempt
def reg(request):
    if request.method =="POST":
       data = json.loads(request.body.decode("utf-8"))
        
       fname=data.get("fname")
       lname=data.get("lname")
       phone=data.get("phone")
       email=data.get("email")
       password=data.get("password")

       Register.objects.create(
             fname=fname,
             lname=lname,
             phone=phone,
             email=email,
             password=password
       )
       return JsonResponse ({"message":"Registered Sucessfull"},status = 201)
    return JsonResponse ({"Error":"Post method only"},status = 405)


@csrf_exempt

def login(request):
    if request.method=="POST":
        data=json.loads(request.body.decode("utf-8"))
        email = data.get("email")
        password = data.get("password")

        user = Register.objects.filter(email=email,password=password)
        if user:
            return JsonResponse({"message":"Login sucessfully"})
        else:
            return JsonResponse({"message":"invalid email or password"})
        
    return JsonResponse({"Error":"POST method only"})

@csrf_exempt
def get_date(request):
    if request.method == "GET":
       data=Register.objects.all()
       sample = []
       for users in data:
           sample.append({
              "Firstname":users.fname,
              "Lastname":users.lname,
              "Phone":users.phone,
              "Email":users.email,
              "Password":users.password
              })
       return JsonResponse({"Details":sample})
    
    return JsonResponse ({"Error":"GET METHOD ONLY"})

@csrf_exempt
def delete_data(request):
    if request.method == "DELETE":
        data = json.loads(request.body.decode("utf-8"))
        Id=data.get("id")
        remove = Register.objects.filter(id=Id)
        if remove.exists():
            remove.delete()
            return JsonResponse({"message":"Deleted sucessfully"})
        else:
            return JsonResponse({"message":"Delete unsucessfull"})
    return JsonResponse({"Error":"DELETE method only"})



@csrf_exempt
def update_data(request):
    if request.method == "PUT":
        data = json.loads(request.body.decode("utf-8"))
        Id = data.get("id")
        if not Register.objects.filter(id=Id).exists():
            return JsonResponse({"Message":"user not found"})
        Register.objects.filter(id=Id).update(
            fname=data.get("fname"),
            lname=data.get("lname"),
            phone=data.get("phone"),
            email=data.get("email"),
            password=data.get("password")
        )
        return JsonResponse({"message":"registered sucessfully"})
    return JsonResponse({"Error":"PUT method only"})