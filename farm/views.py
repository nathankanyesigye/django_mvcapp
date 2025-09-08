from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Avg 
from django.db import models
from .models import Cattle


from .models import Cattle
from .forms import CattleForm

# =========================
# Authentication Views
# =========================

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto-login after registration
            messages.success(request, "Registration successful!")
            return redirect("cattle_list")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome {username}!")
                return redirect("cattle_list")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")

# =========================
# Cattle Management Views
# =========================

@login_required
def cattle_list(request):
    search_query = request.GET.get('search', '')
    health_filter = request.GET.get('health_status', '')
    
    cattle = Cattle.objects.all()
    
    if search_query:
        cattle = cattle.filter(name__icontains=search_query)
    
    if health_filter:
        cattle = cattle.filter(health_status=health_filter)
    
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

@login_required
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

@login_required
def delete_cattle(request, id):
    cattle = get_object_or_404(Cattle, id=id)
    if request.method == "POST":
        cattle.delete()
        messages.success(request, 'Cattle deleted successfully!')
        return redirect("cattle_list")
    
    return render(request, "confirm_delete.html", {"cattle": cattle})

def dashboard(request):
    # Example metrics
    total_cattle = Cattle.objects.count()
    healthy_cattle = Cattle.objects.filter(health_status='Excellent').count()
    critical_cattle = Cattle.objects.filter(health_status='Critical').count()
    average_weight = Cattle.objects.all().aggregate(avg_weight=models.Avg('weight'))['avg_weight'] or 0

    recent_cattle = Cattle.objects.order_by('-id')[:5]  # show last 5 added cattle

    context = {
        'total_cattle': total_cattle,
        'healthy_cattle': healthy_cattle,
        'critical_cattle': critical_cattle,
        'average_weight': round(average_weight, 2),
        'recent_cattle': recent_cattle
    }
    return render(request, 'dashboard.html', context)