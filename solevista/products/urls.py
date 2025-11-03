from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('category/<slug:slug>/', views.category_products, name='products_by_category'),
    path('<slug:slug>/', views.product_detail, name='product_detail'),
]