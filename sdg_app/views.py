from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import VolunteerForm

def home(request):
    return render(request, 'sdg_app/home.html')

def about(request):
    return render(request, 'sdg_app/about.html')

def register(request):
    if request.method == 'POST':
        form = VolunteerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Success! Your volunteer registration has been securely saved to our database.')
            return redirect('register')
    else:
        form = VolunteerForm()
    
    return render(request, 'sdg_app/register.html', {'form': form})