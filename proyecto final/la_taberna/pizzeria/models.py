# pizzeria/models.py  (Django 4.x)
from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import AbstractUser


class Cliente(models.Model):
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    email = models.EmailField(unique=True, blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"


class Direccion(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='direcciones')
    alias = models.CharField(max_length=30, help_text='casa, trabajo...')
    calle = models.CharField(max_length=80)
    numero = models.CharField(max_length=10, blank=True)
    piso = models.CharField(max_length=10, blank=True)
    ciudad = models.CharField(max_length=50, default='')
    codigo_postal = models.CharField(max_length=10, blank=True)
    observaciones = models.TextField(blank=True)
    predeterminada = models.BooleanField(default=False)

    class Meta:
        unique_together = ('cliente', 'alias')
        verbose_name_plural = 'Direcciones'

    def __str__(self):
        return f"{self.alias} - {self.calle} {self.numero}"


class Telefono(models.Model):
    TIPO_CHOICES = [('Móvil', 'Móvil'), ('Fijo', 'Fijo'), ('Trabajo', 'Trabajo')]
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='telefonos')
    numero = models.CharField(max_length=20, unique=True)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='Móvil')

    def __str__(self):
        return self.numero


class Usuario(AbstractUser):
    ROL_CHOICES = [
        ('Administrador', 'Administrador'),
        ('Cajero', 'Cajero'),
        ('Cocinero', 'Cocinero'),
        ('Repartidor', 'Repartidor'),
    ]
    rol = models.CharField(max_length=15, choices=ROL_CHOICES, default='Cajero')
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'


class Proveedor(models.Model):
    nombre = models.CharField(max_length=80, unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    direccion = models.CharField(max_length=150, blank=True)

    class Meta:
        verbose_name_plural = 'Proveedores'

    def __str__(self):
        return self.nombre


class Ingrediente(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    unidad = models.CharField(max_length=20, help_text='gr, ml, unidad')
    stock_actual = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    stock_minimo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    proveedor_pred = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.unidad})"


class Producto(models.Model):
    TIPO_CHOICES = [('Pizza', 'Pizza'), ('Bebida', 'Bebida'), ('Complemento', 'Complemento'), ('Combo', 'Combo'), ('Otro', 'Otro')]
    nombre = models.CharField(max_length=80)
    descripcion = models.TextField(blank=True)
    tipo = models.CharField(max_length=15, choices=TIPO_CHOICES)
    precio_base = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    activo = models.BooleanField(default=True)
    imagen_url = models.URLField(blank=True)

    def __str__(self):
        return self.nombre

    def get_precios(self):
        """Retorna los precios por tamaño para pizzas"""
        return self.tamanio_precios.all()


class TamanioPrecio(models.Model):
    """Modelo para manejar precios por tamaño de pizza"""
    TAMANIO_CHOICES = [
        ('Personal', 'Personal'),
        ('Mediana', 'Mediana'),
        ('Familiar', 'Familiar'),
    ]
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='tamanio_precios')
    tamanio = models.CharField(max_length=15, choices=TAMANIO_CHOICES)
    precio = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        unique_together = ('producto', 'tamanio')
        verbose_name = 'Tamaño y Precio'
        verbose_name_plural = 'Tamaños y Precios'

    def __str__(self):
        return f"{self.producto.nombre} - {self.tamanio}: S/ {self.precio}"


class PizzaIngrediente(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='ingredientes')
    ingrediente = models.ForeignKey(Ingrediente, on_delete=models.CASCADE)
    cantidad = models.DecimalField(max_digits=8, decimal_places=2)
    es_extra = models.BooleanField(default=False)

    class Meta:
        unique_together = ('producto', 'ingrediente')


class Promocion(models.Model):
    TIPO_DESC = [('Porcentaje', 'Porcentaje'), ('Importe', 'Importe')]
    nombre = models.CharField(max_length=60)
    descripcion = models.TextField(blank=True)
    tipo_descuento = models.CharField(max_length=10, choices=TIPO_DESC)
    valor = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField()
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Promociones'

    def __str__(self):
        return self.nombre


class ProductoPromocion(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    promocion = models.ForeignKey(Promocion, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('producto', 'promocion')
        verbose_name_plural = 'Productos en Promoción'


class Pedido(models.Model):
    ESTADO_CHOICES = [
        ('Carrito', 'Carrito'),
        ('Confirmado', 'Confirmado'),
        ('EnPreparacion', 'En Preparación'),
        ('Horneado', 'Horneado'),
        ('EnCamino', 'En Camino'),
        ('Entregado', 'Entregado'),
        ('Cancelado', 'Cancelado'),
    ]
    SERVICIO_CHOICES = [('ParaLlevar', 'Para Llevar'), ('Domicilio', 'Domicilio'), ('Mesa', 'Mesa')]
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True)
    direccion = models.ForeignKey(Direccion, on_delete=models.SET_NULL, null=True, blank=True)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=15, choices=ESTADO_CHOICES, default='Carrito')
    tipo_servicio = models.CharField(max_length=10, choices=SERVICIO_CHOICES, default='Mesa')
    cajero = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='pedidos_cajero')
    cocinero = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='pedidos_cocinero')
    repartidor = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='pedidos_repartidor')
    observaciones = models.TextField(blank=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Pedido {self.id} - {self.estado}"

    def calcular_total(self):
        total = sum(linea.subtotal for linea in self.lineas.all())
        self.total = total
        self.save()
        return total


class LineaPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='lineas')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    tamanio = models.CharField(max_length=15, blank=True, help_text='Para pizzas: Personal, Mediana, Familiar')
    cantidad = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    precio_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    notas = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        self.subtotal = self.cantidad * self.precio_unitario
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.cantidad}x {self.producto.nombre}"


class Pago(models.Model):
    FORMA_CHOICES = [('Efectivo', 'Efectivo'), ('Tarjeta', 'Tarjeta'), ('Transferencia', 'Transferencia'), ('Bizum', 'Bizum'), ('PayPal', 'PayPal'), ('Yape', 'Yape'), ('Plin', 'Plin')]
    ESTADO_CHOICES = [('Pendiente', 'Pendiente'), ('Completado', 'Completado'), ('Reembolsado', 'Reembolsado')]
    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, primary_key=True)
    forma_pago = models.CharField(max_length=15, choices=FORMA_CHOICES)
    importe = models.DecimalField(max_digits=10, decimal_places=2)
    propina = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=12, choices=ESTADO_CHOICES, default='Pendiente')
    referencia_externa = models.CharField(max_length=100, blank=True)


class MovimientoInventario(models.Model):
    TIPO_CHOICES = [('Entrada', 'Entrada'), ('Salida', 'Salida'), ('Ajuste', 'Ajuste')]
    ingrediente = models.ForeignKey(Ingrediente, on_delete=models.CASCADE)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, blank=True)
    tipo = models.CharField(max_length=8, choices=TIPO_CHOICES)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    motivo = models.TextField(blank=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        verbose_name = 'Movimiento de Inventario'
        verbose_name_plural = 'Movimientos de Inventario'
