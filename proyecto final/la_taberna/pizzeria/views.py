from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST
from decimal import Decimal

from .models import Producto, TamanioPrecio, Cliente, Pedido, LineaPedido, Pago
from .cart import Cart


def home(request):
    """Página principal"""
    pizzas_destacadas = Producto.objects.filter(tipo='Pizza', activo=True)[:4]
    combos = Producto.objects.filter(tipo='Combo', activo=True)
    
    context = {
        'pizzas_destacadas': pizzas_destacadas,
        'combos': combos,
    }
    return render(request, 'pizzeria/home.html', context)


def menu(request):
    """Menú de pizzas"""
    pizzas = Producto.objects.filter(tipo='Pizza', activo=True).prefetch_related('tamanio_precios')
    
    # Organizar precios por tamaño
    pizzas_con_precios = []
    for pizza in pizzas:
        precios = {}
        for tp in pizza.tamanio_precios.all():
            precios[tp.tamanio] = tp.precio
        pizzas_con_precios.append({
            'pizza': pizza,
            'precios': precios,
        })
    
    context = {
        'pizzas_con_precios': pizzas_con_precios,
    }
    return render(request, 'pizzeria/menu.html', context)


def bebidas(request):
    """Listado de bebidas"""
    bebidas = Producto.objects.filter(tipo='Bebida', activo=True)
    context = {'bebidas': bebidas}
    return render(request, 'pizzeria/bebidas.html', context)


def combos(request):
    """Listado de combos y ofertas"""
    combos = Producto.objects.filter(tipo='Combo', activo=True)
    context = {'combos': combos}
    return render(request, 'pizzeria/combos.html', context)


def cart_view(request):
    """Ver carrito de compras"""
    cart = Cart(request)
    context = {
        'cart_items': list(cart),
        'cart_total': cart.get_total(),
    }
    return render(request, 'pizzeria/cart.html', context)


@require_POST
def add_to_cart(request):
    """Agregar producto al carrito"""
    cart = Cart(request)
    producto_id = request.POST.get('producto_id')
    tamanio = request.POST.get('tamanio', '')
    cantidad = int(request.POST.get('cantidad', 1))
    precio = request.POST.get('precio')
    
    producto = get_object_or_404(Producto, id=producto_id)
    
    # Si hay precio específico, usarlo
    if precio:
        # Limpiar el precio de caracteres no numéricos
        precio_limpio = precio.replace('S/', '').replace(',', '.').strip()
        try:
            precio = Decimal(precio_limpio)
        except:
            precio = None
    
    cart.add(producto, cantidad=cantidad, tamanio=tamanio, precio=precio)
    
    messages.success(request, f'"{producto.nombre}" agregado al carrito')
    
    # Responder con JSON si es AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': len(cart),
            'message': f'{producto.nombre} agregado al carrito'
        })
    
    # Redirigir a la página anterior
    return redirect(request.META.get('HTTP_REFERER', 'pizzeria:menu'))


@require_POST
def remove_from_cart(request):
    """Eliminar producto del carrito"""
    cart = Cart(request)
    cart_key = request.POST.get('cart_key')
    
    cart.remove(cart_key)
    messages.info(request, 'Producto eliminado del carrito')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': len(cart),
            'cart_total': str(cart.get_total())
        })
    
    return redirect('pizzeria:cart')


@require_POST
def update_cart(request):
    """Actualizar cantidad en el carrito"""
    cart = Cart(request)
    cart_key = request.POST.get('cart_key')
    cantidad = int(request.POST.get('cantidad', 1))
    
    cart.update(cart_key, cantidad)
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': len(cart),
            'cart_total': str(cart.get_total())
        })
    
    return redirect('pizzeria:cart')


def checkout(request):
    """Proceso de checkout"""
    cart = Cart(request)
    
    if len(cart) == 0:
        messages.warning(request, 'Tu carrito está vacío')
        return redirect('pizzeria:menu')
    
    if request.method == 'POST':
        # Crear cliente si no existe
        nombre = request.POST.get('nombre')
        apellidos = request.POST.get('apellidos')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono')
        tipo_servicio = request.POST.get('tipo_servicio', 'Mesa')
        forma_pago = request.POST.get('forma_pago', 'Efectivo')
        observaciones = request.POST.get('observaciones', '')
        
        # Crear o buscar cliente
        cliente, created = Cliente.objects.get_or_create(
            email=email if email else None,
            defaults={'nombre': nombre, 'apellidos': apellidos}
        )
        if not created:
            cliente.nombre = nombre
            cliente.apellidos = apellidos
            cliente.save()
        
        # Crear pedido
        pedido = Pedido.objects.create(
            cliente=cliente,
            tipo_servicio=tipo_servicio,
            observaciones=observaciones,
            estado='Confirmado',
        )
        
        # Crear líneas de pedido
        for item in cart:
            LineaPedido.objects.create(
                pedido=pedido,
                producto_id=item['producto_id'],
                tamanio=item['tamanio'],
                cantidad=item['cantidad'],
                precio_unitario=item['precio_decimal'],
                subtotal=item['subtotal'],
            )
        
        # Calcular total
        pedido.calcular_total()
        
        # Crear pago
        Pago.objects.create(
            pedido=pedido,
            forma_pago=forma_pago,
            importe=pedido.total,
            estado='Pendiente' if forma_pago == 'Efectivo' else 'Completado',
        )
        
        # Limpiar carrito
        cart.clear()
        
        messages.success(request, f'¡Pedido #{pedido.id} confirmado! Total: S/ {pedido.total}')
        return redirect('pizzeria:order_confirmation', pedido_id=pedido.id)
    
    context = {
        'cart_items': list(cart),
        'cart_total': cart.get_total(),
    }
    return render(request, 'pizzeria/checkout.html', context)


def order_confirmation(request, pedido_id):
    """Confirmación de pedido"""
    pedido = get_object_or_404(Pedido, id=pedido_id)
    context = {'pedido': pedido}
    return render(request, 'pizzeria/order_confirmation.html', context)
