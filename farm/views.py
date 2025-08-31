from django.shortcuts import render

# Create your views here.

from .models import Cattle

def cattle_list(request):
    cattle = Cattle.objects.all()
    return render(request, "cattle_list.html", {"cattle": cattle})
