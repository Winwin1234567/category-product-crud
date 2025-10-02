from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),  # ✅ Home page
    
    path("category/", views.category_list, name="category_list"),  # ✅ category list
    path("category/add/", views.add_category, name="add_category"),
    path("category/success/", views.category_success, name="category_success"),
    path("category/update/<int:pk>/", views.update_category, name="update_category"),
    path("category/delete/<int:pk>/", views.delete_category, name="delete_category"),


    path("products/", views.product_list, name="product_list"),
    path("products/add/", views.add_product, name="add_product"),
    
     path('product/update/<int:product_id>/', views.update_product, name='update_product'),
    path("products/delete/<int:pk>/", views.delete_product, name="delete_product"),
]
