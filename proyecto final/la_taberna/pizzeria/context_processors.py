from .cart import Cart


def cart_context(request):
    """Context processor para el carrito"""
    return {'cart': Cart(request)}
