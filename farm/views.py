from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Cattle
from .forms import CattleForm
from django.core.paginator import Paginator

def cattle_list(request):
    # Handle search query
    search_query = request.GET.get('search', '')
    health_filter = request.GET.get('health_status', '')
    
    cattle = Cattle.objects.all()
    
    if search_query:
        cattle = cattle.filter(name__icontains=search_query)
    
    if health_filter:
        cattle = cattle.filter(health_status=health_filter)
    
    # Pagination
    paginator = Paginator(cattle, 10) 
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    if request.method == "POST":
        form = CattleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cattle added successfully!')
            return redirect("cattle_list")
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CattleForm()

    return render(request, "cattle_list.html", {
        "form": form,
        "page_obj": page_obj,
        "search_query": search_query,
        "health_filter": health_filter,
        "health_choices": Cattle.HEALTH_CHOICES
    })

def edit_cattle(request, id):
    cattle = get_object_or_404(Cattle, id=id)
    if request.method == "POST":
        form = CattleForm(request.POST, instance=cattle)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cattle updated successfully!')
            return redirect("cattle_list")
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CattleForm(instance=cattle)
    
    return render(request, "edit_cattle.html", {"form": form, "cattle": cattle})

def delete_cattle(request, id):
    cattle = get_object_or_404(Cattle, id=id)
    if request.method == "POST":
        cattle.delete()
        messages.success(request, 'Cattle deleted successfully!')
        return redirect("cattle_list")
    
    return render(request, "confirm_delete.html", {"cattle": cattle})