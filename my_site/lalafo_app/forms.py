from django import forms
from .models import Product

class Productform(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'product_name',
            'price',
            'phone',
            'product_type',
            'description',
            'product_image',
            'category',
        ]
