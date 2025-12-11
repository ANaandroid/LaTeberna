from django.core.management.base import BaseCommand
from pizzeria.models import Producto, TamanioPrecio, Ingrediente


class Command(BaseCommand):
    help = 'Pobla la base de datos con pizzas, bebidas y combos de La Taberna'

    def handle(self, *args, **options):
        self.stdout.write('Poblando base de datos...')
        
        # Crear ingredientes
        self.crear_ingredientes()
        
        # Crear pizzas
        self.crear_pizzas()
        
        # Crear bebidas
        self.crear_bebidas()
        
        # Crear combos
        self.crear_combos()
        
        self.stdout.write(self.style.SUCCESS('¡Base de datos poblada exitosamente!'))

    def crear_ingredientes(self):
        ingredientes = [
            ('Salame', 'gr'),
            ('Cabanoci', 'gr'),
            ('Jamón', 'gr'),
            ('Aceituna', 'unidad'),
            ('Pimentón', 'gr'),
            ('Piña', 'gr'),
            ('Champiñones', 'gr'),
            ('Chorizo', 'gr'),
            ('Salchicha', 'gr'),
            ('Queso Mozzarella', 'gr'),
            ('Salsa de Tomate', 'ml'),
        ]
        
        for nombre, unidad in ingredientes:
            Ingrediente.objects.get_or_create(
                nombre=nombre,
                defaults={'unidad': unidad, 'stock_actual': 1000, 'stock_minimo': 100}
            )
        
        self.stdout.write(f'  [OK] {len(ingredientes)} ingredientes creados')

    def crear_pizzas(self):
        pizzas_data = [
            {
                'nombre': 'Taberna (de la casa)',
                'descripcion': 'Salame, cabanoci, jamón, aceituna, pimentón',
                'precios': {'Personal': 17.00, 'Mediana': 30.00, 'Familiar': 46.00}
            },
            {
                'nombre': 'Hawaiana Clásica',
                'descripcion': 'Piña y jamón',
                'precios': {'Personal': 17.00, 'Mediana': 30.00, 'Familiar': 46.00}
            },
            {
                'nombre': 'Hawaiana con Champiñones',
                'descripcion': 'Piña, champiñones y jamón',
                'precios': {'Personal': 17.00, 'Mediana': 30.00, 'Familiar': 46.90}
            },
            {
                'nombre': 'Carnívora',
                'descripcion': 'Salame, chorizo, salchicha, cabanoci',
                'precios': {'Personal': 17.00, 'Mediana': 30.00, 'Familiar': 46.00}
            },
            {
                'nombre': '4 Estaciones',
                'descripcion': 'Salame, hawaiana, chorizo, champiñones',
                'precios': {'Familiar': 46.00}  # Solo familiar
            },
            {
                'nombre': 'Vegetariana',
                'descripcion': 'Champiñones, pimentón, aceituna',
                'precios': {'Personal': 17.00, 'Mediana': 30.00, 'Familiar': 46.00}
            },
            {
                'nombre': 'Americana',
                'descripcion': 'Jamón',
                'precios': {'Personal': 16.50, 'Mediana': 29.90, 'Familiar': 45.90}
            },
            {
                'nombre': 'Salame',
                'descripcion': 'Salame',
                'precios': {'Personal': 17.00, 'Mediana': 30.00, 'Familiar': 46.00}
            },
            {
                'nombre': 'Mixta',
                'descripcion': 'Chorizo, salchicha, aceituna',
                'precios': {'Personal': 16.90, 'Mediana': 29.90, 'Familiar': 45.90}
            },
            {
                'nombre': 'Salchicha',
                'descripcion': 'Salchicha',
                'precios': {'Personal': 16.90, 'Mediana': 29.90, 'Familiar': 45.90}
            },
            {
                'nombre': 'Chorizo',
                'descripcion': 'Chorizo',
                'precios': {'Personal': 17.00, 'Mediana': 30.00, 'Familiar': 46.00}
            },
            {
                'nombre': 'Al Gusto',
                'descripcion': 'Hasta 5 ingredientes a tu elección',
                'precios': {'Personal': 17.50, 'Mediana': 30.90, 'Familiar': 47.00}
            },
        ]
        
        count = 0
        for pizza_data in pizzas_data:
            producto, created = Producto.objects.get_or_create(
                nombre=pizza_data['nombre'],
                tipo='Pizza',
                defaults={
                    'descripcion': pizza_data['descripcion'],
                    'activo': True,
                }
            )
            
            if created:
                count += 1
            
            # Crear precios por tamaño
            for tamanio, precio in pizza_data['precios'].items():
                TamanioPrecio.objects.get_or_create(
                    producto=producto,
                    tamanio=tamanio,
                    defaults={'precio': precio}
                )
        
        self.stdout.write(f'  [OK] {len(pizzas_data)} pizzas creadas')

    def crear_bebidas(self):
        bebidas_data = [
            {'nombre': 'Chicha Morada (Jarra 1300ml)', 'descripcion': 'Jarra de chicha morada 1300ml', 'precio': 9.00},
            {'nombre': 'Emoliente (Jarra 1300ml)', 'descripcion': 'Jarra de emoliente 1300ml', 'precio': 11.00},
            {'nombre': 'Chicha Morada (Vaso)', 'descripcion': 'Vaso de chicha morada', 'precio': 3.00},
            {'nombre': 'Emoliente (Vaso)', 'descripcion': 'Vaso de emoliente', 'precio': 5.00},
            {'nombre': 'Café', 'descripcion': 'Taza de café caliente', 'precio': 3.00},
            {'nombre': 'Vino Caliente', 'descripcion': 'Taza de vino caliente', 'precio': 11.00},
            {'nombre': 'Mate / Manzanilla / Anís / Té', 'descripcion': 'Infusiones a elección', 'precio': 3.00},
        ]
        
        for bebida in bebidas_data:
            Producto.objects.get_or_create(
                nombre=bebida['nombre'],
                tipo='Bebida',
                defaults={
                    'descripcion': bebida['descripcion'],
                    'precio_base': bebida['precio'],
                    'activo': True,
                }
            )
        
        self.stdout.write(f'  [OK] {len(bebidas_data)} bebidas creadas')

    def crear_combos(self):
        combos_data = [
            {
                'nombre': 'Combo Pequeño',
                'descripcion': '1 Pizza Familiar + 1 Personal',
                'precio': 60.00
            },
            {
                'nombre': 'Combo Mediano',
                'descripcion': '1 Pizza Familiar + 1 Mediana',
                'precio': 72.00
            },
            {
                'nombre': 'Combo Doble',
                'descripcion': '2 Pizzas Familiares',
                'precio': 86.00
            },
            {
                'nombre': 'Combo Triple',
                'descripcion': '3 Pizzas Familiares',
                'precio': 123.00
            },
        ]
        
        for combo in combos_data:
            Producto.objects.get_or_create(
                nombre=combo['nombre'],
                tipo='Combo',
                defaults={
                    'descripcion': combo['descripcion'],
                    'precio_base': combo['precio'],
                    'activo': True,
                }
            )
        
        self.stdout.write(f'  [OK] {len(combos_data)} combos creados')
