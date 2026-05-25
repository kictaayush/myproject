from django.urls import path
from . import views

urlpatterns = [

    # HTML Pages
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('cart/', views.cart, name='cart'),

    # Cart Operations
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('increase-qty/<int:id>/', views.increase_qty, name='increase_qty'),
    path('decrease-qty/<int:id>/', views.decrease_qty, name='decrease_qty'),
    path('remove-item/<int:id>/', views.remove_item, name='remove_item'),
    path('clear-cart/', views.clear_cart, name='clear_cart'),

    # Product CRUD (HTML)
    path('add-product/', views.add_product, name='add_product'),
    path('update-product/<int:id>/', views.update_product, name='update_product'),
    path('delete-product/<int:id>/', views.delete_product, name='delete_product'),

    # =========================
    # REST APIs
    # =========================

    # GET All Products
    path('api/products/', views.product_list_api, name='product_list_api'),

    # GET Single Product
    path('api/products/<int:id>/', views.product_detail_api, name='product_detail_api'),

    # CREATE Product
    path('api/create-product/', views.create_product_api, name='create_product_api'),

    # UPDATE Product
    path('api/update-product/<int:id>/', views.update_product_api, name='update_product_api'),

    # DELETE Product
    path('api/delete-product/<int:id>/', views.delete_product_api, name='delete_product_api'),
]