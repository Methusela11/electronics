from django.urls import path

from electro_app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('shop/', views.shop, name='shop'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('contact/', views.contact, name='contact'),
    path('bestseller/', views.bestseller, name='bestseller'),
    path('single/', views.single, name='single'),

]