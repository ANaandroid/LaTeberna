from django.urls import path
from . import views

app_name = 'pizzeria'

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('bebidas/', views.bebidas, name='bebidas'),
    path('combos/', views.combos, name='combos'),
    path('carrito/', views.cart_view, name='cart'),
    path('carrito/agregar/', views.add_to_cart, name='add_to_cart'),
    path('carrito/eliminar/', views.remove_from_cart, name='remove_from_cart'),
    path('carrito/actualizar/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('pedido/<int:pedido_id>/confirmacion/', views.order_confirmation, name='order_confirmation'),
]
