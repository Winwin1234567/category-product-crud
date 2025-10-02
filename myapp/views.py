from django.shortcuts import render,redirect,get_object_or_404

from .models import ProductCategory

# Create your views here.

from .models import Product

def home(request):
    return render(request, "home.html")

def category_list(request):
    categories = ProductCategory.objects.all()
    return render(request, "categories/category_list.html", {"categories": categories})

def add_category(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        if name:  # simple validation
            ProductCategory.objects.create(name=name, description=description)
            return redirect("category_list")  # or any success page
    return render(request, "categories/add_category.html")

def category_success(request):
    return render(request, "categories/success.html")




def update_category(request, pk):
    category = get_object_or_404(ProductCategory, id=pk)

    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")

        if name:
            category.name = name
            category.description = description
            category.save()
            return redirect("category_list")  # redirect to category list

    return render(request, "categories/update_category.html", {"category": category})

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
    categories = ProductCategory.objects.all()  # to populate select dropdown

    if request.method == "POST":
        category_id = request.POST.get("category")
        name = request.POST.get("name")
        description = request.POST.get("description")
        image = request.FILES.get("image")  # handle file upload

        if category_id and name:
            category = ProductCategory.objects.get(id=category_id)
            Product.objects.create(
                category=category,
                name=name,
                description=description,
                image=image
            )
            return redirect("product_list")  # redirect after saving

    return render(request, "products/add_product.html", {"categories": categories})
 
def update_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    categories = ProductCategory.objects.all()

    if request.method == "POST":
        category_id = request.POST.get("category")
        name = request.POST.get("name")
        description = request.POST.get("description")
        image = request.FILES.get("image")

        if category_id and name:
            category = ProductCategory.objects.get(id=category_id)
            product.category = category
            product.name = name
            product.description = description

            if image:  # update image only if a new file is uploaded
                product.image = image

            product.save()
            return redirect("product_list")  # redirect after updating

    return render(request, "products/update_product.html", {"product": product, "categories": categories})

def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    return render(request, "products/delete_product.html", {"product": product})