# views.py
from django.shortcuts import render, redirect
from .models import Cattle

def cattle_list(request):
    if request.method == "POST":
        # get data from form
        name = request.POST.get("name")
        age = request.POST.get("age")
        breed = request.POST.get("breed")
        health_status = request.POST.get("health_status")
        
        # create new cow
        Cattle.objects.create(name=name, age=age, breed=breed, health_status=health_status)
        
        # redirect to the same page to show updated table
        return redirect("cattle_list")  # make sure 'cattle_list' is your URL name

    # GET request - show all cows
    cattle = Cattle.objects.all()
    return render(request, "cattle_list.html", {"cattle": cattle})
