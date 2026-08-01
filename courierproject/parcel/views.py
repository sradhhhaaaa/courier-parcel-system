from django.shortcuts import render, redirect, get_object_or_404
from .models import Parcel
from .forms import ParcelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
def home(request):
    return render(request, 'home.html')

def add_parcel(request):
    if request.method == 'POST':
        form = ParcelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_parcels')
    else:
        form = ParcelForm()

    return render(request, 'add_parcel.html', {'form': form})

def view_parcels(request):
    parcels = Parcel.objects.all()
    return render(request, 'view_parcels.html', {'parcels': parcels})

def edit_parcel(request, id):
    parcel = get_object_or_404(Parcel, id=id)

    if request.method == 'POST':
        form = ParcelForm(request.POST, instance=parcel)
        if form.is_valid():
            form.save()
            return redirect('view_parcels')
    else:
        form = ParcelForm(instance=parcel)

    return render(request, 'add_parcel.html', {'form': form})
def delete_parcel(request, id):
    parcel = get_object_or_404(Parcel, id=id)
    parcel.delete()
    return redirect('view_parcels')
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})
def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})
def logout_user(request):
    logout(request)
    return redirect('login')