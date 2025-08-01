from django.shortcuts import render, redirect
from .models import Record
from .forms import BirthForm
from django.contrib import messages

# Create your views here.
def home(request):
    return render(request, 'home.html', {'babys' : Record.objects.all()})


def create(request):
    if request.method == 'POST':
        form = BirthForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Вы успешно родили ребёнка на этот сраный свет. Довольны?')
            return redirect('home')
        
    else:
        form = BirthForm()
    return render(request, 'create.html', {'form' : form})