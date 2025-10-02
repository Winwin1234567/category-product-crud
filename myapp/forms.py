from django import forms
from .models import ProductCategory,Product

class ProductCategoryForm(forms.ModelForm):
    class Meta:
        model = ProductCategory
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["category", "name", "description", "image"]
        widgets = {
            "category": forms.Select(attrs={"class": "form-select"}),       # Bootstrap select
            "name": forms.TextInput(attrs={"class": "form-control"}),        # Bootstrap text input
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),  # Bootstrap textarea
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),         # Bootstrap file input
        }