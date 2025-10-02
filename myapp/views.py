from django.shortcuts import render,redirect,get_object_or_404
from .forms import ProductCategoryForm
from .models import ProductCategory
from .forms import ProductForm
# Create your views here.

from .models import Product

def home(request):
    return render(request, "home.html")

def category_list(request):
    categories = ProductCategory.objects.all()
    return render(request, "categories/category_list.html", {"categories": categories})

def add_category(request):
    if request.method == "POST":
        form = ProductCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("category_success")  # redirect after saving
    else:
        form = ProductCategoryForm()

    return render(request, "categories/add_category.html", {"form": form})


def category_success(request):
    return render(request, "categories/success.html")

def update_category(request, pk):
    category = get_object_or_404(ProductCategory, pk=pk)
    if request.method == "POST":
        form = ProductCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect("category_list")
    else:
        form = ProductCategoryForm(instance=category)
    return render(request, "categories/add_category.html", {"form": form, "category": category})

def delete_category(request, pk):
    category = get_object_or_404(ProductCategory, pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect("category_list")
    return render(request, "categories/delete_category.html", {"category": category})

def product_list(request):
    products = Product.objects.select_related("category").all()
    return render(request, "products/product_list.html", {"products": products})



def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)  # ✅ include request.FILES
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "products/add_product.html", {"form": form})

def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)
    return render(request, "products/add_product.html", {"form": form, "product": product})

def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    return render(request, "products/delete_product.html", {"product": product})