from django.contrib import admin
from .models import (
    Cliente, Direccion, Telefono, Usuario, Proveedor, Ingrediente,
    Producto, TamanioPrecio, PizzaIngrediente, Promocion, ProductoPromocion,
    Pedido, LineaPedido, Pago, MovimientoInventario
)


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellidos', 'email', 'fecha_registro')
    search_fields = ('nombre', 'apellidos', 'email')
    list_filter = ('fecha_registro',)


@admin.register(Direccion)
class DireccionAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'alias', 'calle', 'numero', 'ciudad', 'predeterminada')
    list_filter = ('ciudad', 'predeterminada')
    search_fields = ('calle', 'ciudad')


@admin.register(Telefono)
class TelefonoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'numero', 'tipo')
    list_filter = ('tipo',)


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'rol', 'activo', 'is_staff')
    list_filter = ('rol', 'activo', 'is_staff')
    search_fields = ('username', 'email')


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'email')
    search_fields = ('nombre',)


@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'unidad', 'stock_actual', 'stock_minimo', 'proveedor_pred')
    list_filter = ('proveedor_pred',)
    search_fields = ('nombre',)


class TamanioPrecioInline(admin.TabularInline):
    model = TamanioPrecio
    extra = 3


class PizzaIngredienteInline(admin.TabularInline):
    model = PizzaIngrediente
    extra = 3


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'precio_base', 'activo')
    list_filter = ('tipo', 'activo')
    search_fields = ('nombre',)
    inlines = [TamanioPrecioInline, PizzaIngredienteInline]


@admin.register(TamanioPrecio)
class TamanioPrecioAdmin(admin.ModelAdmin):
    list_display = ('producto', 'tamanio', 'precio')
    list_filter = ('tamanio',)


@admin.register(PizzaIngrediente)
class PizzaIngredienteAdmin(admin.ModelAdmin):
    list_display = ('producto', 'ingrediente', 'cantidad', 'es_extra')
    list_filter = ('es_extra',)


@admin.register(Promocion)
class PromocionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo_descuento', 'valor', 'fecha_inicio', 'fecha_fin', 'activa')
    list_filter = ('tipo_descuento', 'activa')


@admin.register(ProductoPromocion)
class ProductoPromocionAdmin(admin.ModelAdmin):
    list_display = ('producto', 'promocion')


class LineaPedidoInline(admin.TabularInline):
    model = LineaPedido
    extra = 1


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'estado', 'tipo_servicio', 'fecha_hora', 'total')
    list_filter = ('estado', 'tipo_servicio', 'fecha_hora')
    search_fields = ('cliente__nombre',)
    inlines = [LineaPedidoInline]


@admin.register(LineaPedido)
class LineaPedidoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'producto', 'tamanio', 'cantidad', 'precio_unitario', 'subtotal')


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'forma_pago', 'importe', 'propina', 'estado', 'fecha_hora')
    list_filter = ('forma_pago', 'estado')


@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):
    list_display = ('ingrediente', 'tipo', 'cantidad', 'fecha', 'usuario')
    list_filter = ('tipo', 'fecha')
