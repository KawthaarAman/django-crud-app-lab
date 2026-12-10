from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views.generic import CreateView
from .models import Flowers, Gift
from .forms import FlowerForm, GiftForm

def homepage(request):
    return render(request, 'homepage.html', {
        'my_name': 'Kawthar',
        'is_logged_in': False,
    })

def flower_list(request):
    flowers = Flowers.objects.all()
    return render(request, 'flower_list.html', {'flowers': flowers})

def flower_details(request, id):
    flower = Flowers.objects.get(id=id)
    return render(request, 'flower_details.html', {'flower': flower})

def flower_create(request):
    if request.method == 'POST':
        form = FlowerForm(request.POST) 
        if form.is_valid(): 
            form.save() 
            return redirect('/flowers/')
    form = FlowerForm()
    return render(request, 'flower_form.html', {'form': form})

def update_flower(request, id):
    flower = Flowers.objects.get(id=id)
    if request.method == 'POST':
        form = FlowerForm(request.POST, instance=flower) 
        if form.is_valid(): 
            form.save() 
            return redirect('/flowers/')
    form = FlowerForm(instance=flower) 
    return render(request, 'flower_form.html', {'form': form})

def delete_flower(request, id):
    flower = Flowers.objects.get(id=id)
    flower.delete()
    return redirect('/flowers/')

class FlowerCreateView(CreateView):
    model = Flowers
    template_name = 'flower_form.html'
    form_class = FlowerForm
    success_url = '/flowers/'

def gift_list(request):
    gifts = Gift.objects.all()
    return render(request, 'gift_list.html', {'gifts': gifts})

def gift_details(request, id):
    gift = Gift.objects.get(id=id)
    return render(request, 'gift_details.html', {'gift': gift})

def gift_create(request):
    if request.method == 'POST':
        form = GiftForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/gifts/')
    form = GiftForm()
    return render(request, 'gift_form.html', {'form': form})

def update_gift(request, id):
    gift = Gift.objects.get(id=id)
    if request.method == 'POST':
        form = GiftForm(request.POST, instance=gift)
        if form.is_valid():
            form.save()
            return redirect('/gifts/')
    form = GiftForm(instance=gift)
    return render(request, 'gift_form.html', {'form': form})

def delete_gift(request, id):
    gift = Gift.objects.get(id=id)
    gift.delete()
    return redirect('/gifts/')

class GiftCreateView(CreateView):
    model = Gift
    template_name = 'gift_form.html'
    form_class = GiftForm
    success_url = '/gifts/'

from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  # or your home