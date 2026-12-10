from django import forms
from .models import Flowers, Gift

class FlowerForm(forms.ModelForm):
    class Meta: 
        model = Flowers
        fields = ['name', 'price', 'is_best_seller']

class GiftForm(forms.ModelForm):
    class Meta:
        model = Gift
        fields = ['name', 'price', 'in_stock', 'flower']
