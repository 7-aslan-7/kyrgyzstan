from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('main/', views.main_page, name='main'),
    path('aiyl/', views.aiyl_page, name='aiyl'),
    path('aiyl2/', views.aiyl2_page, name='aiyl2'),
    path('products.js', views.products_js, name='products_js'),  # наш ES module
]
