from decimal import Decimal
from .models import Producto, TamanioPrecio


class Cart:
    """Clase para manejar el carrito de compras en la sesión"""
    
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, producto, cantidad=1, tamanio=None, precio=None):
        """Agregar producto al carrito"""
        producto_id = str(producto.id)
        
        # Crear clave única para producto + tamaño
        if tamanio:
            cart_key = f"{producto_id}_{tamanio}"
        else:
            cart_key = producto_id
        
        if cart_key not in self.cart:
            # Determinar precio
            if precio:
                precio_final = Decimal(str(precio))
            elif tamanio and producto.tipo == 'Pizza':
                try:
                    tp = TamanioPrecio.objects.get(producto=producto, tamanio=tamanio)
                    precio_final = tp.precio
                except TamanioPrecio.DoesNotExist:
                    precio_final = producto.precio_base
            else:
                precio_final = producto.precio_base
            
            self.cart[cart_key] = {
                'producto_id': producto.id,
                'nombre': producto.nombre,
                'cantidad': 0,
                'precio': str(precio_final),
                'tamanio': tamanio or '',
                'tipo': producto.tipo,
            }
        
        self.cart[cart_key]['cantidad'] += cantidad
        self.save()

    def remove(self, cart_key):
        """Eliminar producto del carrito"""
        if cart_key in self.cart:
            del self.cart[cart_key]
            self.save()

    def update(self, cart_key, cantidad):
        """Actualizar cantidad de un producto"""
        if cart_key in self.cart:
            if cantidad > 0:
                self.cart[cart_key]['cantidad'] = cantidad
            else:
                del self.cart[cart_key]
            self.save()

    def save(self):
        """Guardar cambios en la sesión"""
        self.session['cart'] = self.cart
        self.session.modified = True

    def clear(self):
        """Vaciar el carrito"""
        self.session['cart'] = {}
        self.session.modified = True

    def __iter__(self):
        """Iterar sobre los items del carrito"""
        for key, item in self.cart.items():
            item['cart_key'] = key
            item['precio_decimal'] = Decimal(item['precio'])
            item['subtotal'] = item['precio_decimal'] * item['cantidad']
            yield item

    def __len__(self):
        """Número total de items en el carrito"""
        return sum(item['cantidad'] for item in self.cart.values())

    def get_total(self):
        """Total del carrito"""
        return sum(Decimal(item['precio']) * item['cantidad'] for item in self.cart.values())

    def get_items_count(self):
        """Cantidad de items únicos"""
        return len(self.cart)
