from docx import Document
from docx.shared import Inches, Pt, Cm, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# Crear documento
doc = Document()

# === CONFIGURAR MARGENES APA7 (2.54 cm = 1 pulgada) ===
sections = doc.sections
for section in sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

# === CONFIGURAR ESTILO NORMAL APA7 ===
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
paragraph_format = style.paragraph_format
paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE
paragraph_format.space_after = Pt(0)
paragraph_format.space_before = Pt(0)

# Configurar fuente para encabezados
for i in range(1, 4):
    heading_style = doc.styles[f'Heading {i}']
    heading_style.font.name = 'Times New Roman'
    heading_style.font.bold = True
    heading_style.font.size = Pt(12)
    heading_style.font.color.rgb = None  # Negro
    heading_style.paragraph_format.space_before = Pt(12)
    heading_style.paragraph_format.space_after = Pt(12)

# ==========================================
# PORTADA APA7
# ==========================================
for _ in range(6):
    doc.add_paragraph()

# Titulo del trabajo
titulo = doc.add_paragraph()
titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = titulo.add_run("Sistema Web de Pedidos para Pizzeria La Taberna")
run.bold = True
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph()
doc.add_paragraph()

# Subtitulo
subtitulo = doc.add_paragraph()
subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitulo.add_run("Proyecto Final del Curso")
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

# Autor
autor = doc.add_paragraph()
autor.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = autor.add_run("[Nombre del Estudiante]")
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph()

# Institucion
institucion = doc.add_paragraph()
institucion.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = institucion.add_run("Universidad Nacional")
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph()

# Curso
curso = doc.add_paragraph()
curso.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = curso.add_run("Metodologias de Desarrollo de Software")
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph()

# Docente
docente = doc.add_paragraph()
docente.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = docente.add_run("Docente: [Nombre del Docente]")
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph()

# Fecha
fecha = doc.add_paragraph()
fecha.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = fecha.add_run("Diciembre de 2025")
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_page_break()

# ==========================================
# INDICE
# ==========================================
indice_titulo = doc.add_paragraph()
indice_titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = indice_titulo.add_run("Indice")
run.bold = True
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph()

indice_items = [
    ("1. Nombre del Proyecto", "3"),
    ("2. Detalles de la Organizacion", "3"),
    ("   2.1 Informacion General", "3"),
    ("   2.2 Descripcion del Negocio", "3"),
    ("   2.3 Mision y Vision", "4"),
    ("3. Descripcion del Problema", "4"),
    ("   3.1 Situacion Actual", "4"),
    ("   3.2 Problematica Identificada", "5"),
    ("4. Definicion de Objetivos", "5"),
    ("   4.1 Objetivo General", "5"),
    ("   4.2 Objetivos Especificos", "6"),
    ("5. Recursos del Proyecto", "6"),
    ("6. Cronograma de Actividades", "7"),
    ("7. Presupuesto y Financiamiento", "8"),
    ("8. Analisis de Requerimientos", "9"),
    ("9. Arquitectura del Sistema", "10"),
    ("10. Funcionalidades del Sistema", "12"),
    ("11. Configuracion Tecnica", "13"),
    ("12. Plan de Pruebas", "14"),
    ("13. Manual de Instalacion", "15"),
    ("14. Conclusiones", "16"),
    ("15. Referencias", "16"),
]

for item, pagina in indice_items:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Cm(15), alignment=2)  # Right aligned
    p.add_run(item)
    p.add_run("\t")
    p.add_run(pagina)

doc.add_page_break()

# ==========================================
# CONTENIDO
# ==========================================

# Funcion para agregar parrafos con sangria APA
def add_apa_paragraph(text, indent=True):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.27)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

# Funcion para agregar encabezado nivel 1 APA (centrado, negrita)
def add_heading_1(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run(text)
    run.bold = True
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

# Funcion para agregar encabezado nivel 2 APA (alineado izquierda, negrita)
def add_heading_2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run(text)
    run.bold = True
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

# Funcion para agregar encabezado nivel 3 APA (alineado izquierda, negrita, cursiva)
def add_heading_3(text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.27)
    p.paragraph_format.space_before = Pt(12)
    run = p.add_run(text)
    run.bold = True
    run.italic = True
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

# === 1. NOMBRE DEL PROYECTO ===
add_heading_1("1. Nombre del Proyecto")
add_apa_paragraph(
    'El presente proyecto se denomina "Pagina de Pedidos para la Pizzeria La Taberna". '
    'Consiste en un sistema web integral para la gestion de pedidos en linea de una pizzeria '
    'artesanal, que permite a los clientes visualizar el menu completo, personalizar sus '
    'pedidos por tamano, agregar productos al carrito de compras y realizar pedidos de '
    'forma digital con seguimiento en tiempo real.'
)

# === 2. DETALLES DE LA ORGANIZACION ===
add_heading_1("2. Detalles de la Organizacion")

add_heading_2("2.1 Informacion General")
add_apa_paragraph(
    'La Pizzeria La Taberna es un negocio familiar ubicado en la ciudad de Espinar, '
    'departamento de Cusco. A continuacion se presentan los datos generales de la organizacion:'
)

# Tabla de informacion general
table = doc.add_table(rows=10, cols=2)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER
data = [
    ('Razon Social', 'Pizzeria La Taberna'),
    ('RUC', '(Por definir)'),
    ('Tipo de Negocio', 'Restaurante - Pizzeria Artesanal'),
    ('Departamento', 'Cusco'),
    ('Provincia', 'Espinar'),
    ('Distrito', 'Espinar'),
    ('Direccion', 'Calle Leoncio Prado S/N'),
    ('Telefono', '901811662'),
    ('Email', 'lataberna.pizzeria@gmail.com'),
    ('Horario', 'Lunes a Domingo: 5:00 PM - 11:00 PM'),
]
for i, (campo, info) in enumerate(data):
    cell1 = table.rows[i].cells[0]
    cell2 = table.rows[i].cells[1]
    cell1.text = campo
    cell2.text = info
    for cell in [cell1, cell2]:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)

doc.add_paragraph()

add_heading_2("2.2 Descripcion del Negocio")
add_apa_paragraph(
    'La Pizzeria La Taberna es un establecimiento dedicado a la preparacion y venta de '
    'pizzas artesanales con ingredientes frescos y de alta calidad. El negocio se caracteriza '
    'por ofrecer una amplia variedad de pizzas en tres tamanos: Personal, Mediana y Familiar. '
    'Ademas, cuenta con servicios de atencion en mesa, para llevar y delivery, complementando '
    'su oferta con bebidas tradicionales y combos especiales.'
)

add_heading_2("2.3 Mision")
add_apa_paragraph(
    'Ofrecer a nuestros clientes pizzas artesanales de la mas alta calidad, preparadas con '
    'ingredientes frescos y el sabor tradicional que nos caracteriza, brindando una experiencia '
    'gastronomica memorable en un ambiente acogedor.'
)

add_heading_2("2.4 Vision")
add_apa_paragraph(
    'Ser la pizzeria lider en la provincia de Espinar, reconocida por la excelencia de '
    'nuestros productos, la innovacion en nuestro menu y la calidad de nuestro servicio, '
    'expandiendo nuestra marca a otras localidades de la region Cusco.'
)

doc.add_page_break()

# === 3. DESCRIPCION DEL PROBLEMA ===
add_heading_1("3. Descripcion del Problema")

add_heading_2("3.1 Situacion Actual")
add_apa_paragraph(
    'Actualmente, la Pizzeria La Taberna opera con un sistema de gestion completamente '
    'manual que presenta diversas limitaciones operativas. El registro de pedidos se realiza '
    'en papel o cuadernos, la comunicacion con los clientes es principalmente telefonica y '
    'presencial, el control de inventario es manual y esporadico, no existe una base de datos '
    'organizada de clientes, y el seguimiento de pedidos se realiza de manera visual y verbal.'
)

add_heading_2("3.2 Problematica Identificada")
add_apa_paragraph(
    'Se han identificado los siguientes problemas principales que afectan la operacion del negocio:'
)

problemas = [
    'Demora en la atencion: Los pedidos telefonicos requieren tiempo adicional para ser registrados manualmente, generando perdida de clientes por tiempos de espera.',
    'Errores en pedidos: Las confusiones en tamanos, ingredientes o cantidades por comunicacion verbal causan insatisfaccion del cliente y perdidas economicas.',
    'Descontrol de inventario: La falta de seguimiento automatizado del stock genera faltantes inesperados y compras de emergencia.',
    'Perdida de datos de clientes: La informacion no almacenada impide implementar estrategias de marketing y fidelizacion.',
    'Saturacion en horas pico: La dificultad para gestionar multiples pedidos simultaneos provoca retrasos, errores y estres del personal.',
    'Alcance limitado: Los clientes no pueden ordenar fuera del horario de atencion telefonica, perdiendo ventas potenciales.',
]

for problema in problemas:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + problema)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_paragraph()

add_heading_2("3.3 Justificacion del Proyecto")
add_apa_paragraph(
    'La implementacion de un sistema web de pedidos permitira automatizar el proceso de '
    'toma de pedidos, reducir los errores humanos en la comunicacion, ampliar el horario '
    'de recepcion de pedidos a 24/7, mejorar significativamente la experiencia del cliente, '
    'generar reportes para la toma de decisiones gerenciales y fidelizar clientes mediante '
    'el registro de sus preferencias.'
)

# === 4. DEFINICION DE OBJETIVOS ===
add_heading_1("4. Definicion de Objetivos")

add_heading_2("4.1 Objetivo General")
add_apa_paragraph(
    'Desarrollar e implementar un sistema web de gestion de pedidos para la Pizzeria '
    'La Taberna que automatice el proceso de ventas, mejore la experiencia del cliente '
    'y optimice la operacion interna del negocio, utilizando tecnologias modernas como '
    'Django y SQLite.'
)

add_heading_2("4.2 Objetivos Especificos")
add_apa_paragraph('Los objetivos especificos del proyecto son los siguientes:', indent=False)

objetivos = [
    'Disenar e implementar una interfaz web responsive y atractiva que muestre el catalogo completo de productos con imagenes, descripciones y precios diferenciados por tamano.',
    'Desarrollar un sistema de carrito de compras con funcionalidades de agregar, modificar cantidad, eliminar productos y calculo automatico de totales.',
    'Implementar un modulo de gestion de clientes que registre informacion personal, direcciones multiples y telefonos de contacto.',
    'Crear un sistema de seguimiento de pedidos con estados: Carrito, Confirmado, En Preparacion, Horneado, En Camino, Entregado y Cancelado.',
    'Desarrollar un panel de administracion Django para gestion de productos, categorias, ingredientes, promociones y reportes.',
    'Implementar un modulo de control de inventario con alertas de stock minimo.',
    'Integrar multiples metodos de pago: Efectivo, Yape, Plin, Tarjeta y Transferencia.',
    'Desarrollar un sistema de promociones y descuentos con fechas de vigencia.',
]

for i, obj in enumerate(objetivos, 1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run(f"{i}. {obj}")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_page_break()

# === 5. RECURSOS DEL PROYECTO ===
add_heading_1("5. Recursos del Proyecto")

add_heading_2("5.1 Recursos de Software")
add_apa_paragraph(
    'Para el desarrollo del sistema se utilizaran las siguientes herramientas y tecnologias:'
)

# Tabla de recursos de software
table = doc.add_table(rows=6, cols=3)
table.style = 'Table Grid'
headers = ['Categoria', 'Tecnologia', 'Uso']
for i, h in enumerate(headers):
    table.rows[0].cells[i].text = h
    for run in table.rows[0].cells[i].paragraphs[0].runs:
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)

software = [
    ('Lenguajes', 'Python, HTML5, CSS3, JavaScript', 'Backend y Frontend'),
    ('Framework', 'Django 4.x', 'Desarrollo web'),
    ('Base de Datos', 'SQLite3', 'Almacenamiento'),
    ('IDE', 'Visual Studio Code', 'Desarrollo'),
    ('Control de Versiones', 'Git y GitHub', 'Versionamiento'),
]
for i, (cat, tec, uso) in enumerate(software, 1):
    table.rows[i].cells[0].text = cat
    table.rows[i].cells[1].text = tec
    table.rows[i].cells[2].text = uso

doc.add_paragraph()

add_heading_2("5.2 Recursos Humanos")
add_apa_paragraph(
    'El equipo de desarrollo estara conformado por los siguientes roles:'
)

roles = [
    'Jefe de Proyecto: Responsable de la planificacion, cronograma y seguimiento.',
    'Analista de Sistemas: Encargado del levantamiento de requerimientos y casos de uso.',
    'Desarrollador Backend: Implementacion de modelos Django, vistas y logica de negocio.',
    'Desarrollador Frontend: Diseno e implementacion de interfaces de usuario.',
    'Tester/QA: Elaboracion y ejecucion del plan de pruebas.',
]
for rol in roles:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + rol)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# === 6. CRONOGRAMA ===
doc.add_page_break()
add_heading_1("6. Cronograma de Actividades")

add_apa_paragraph(
    'El proyecto se desarrollara en un periodo de 13 semanas, distribuidas en las '
    'siguientes fases:'
)

# Tabla de cronograma
table = doc.add_table(rows=8, cols=3)
table.style = 'Table Grid'
headers = ['Fase', 'Semanas', 'Actividades']
for i, h in enumerate(headers):
    table.rows[0].cells[i].text = h
    for run in table.rows[0].cells[i].paragraphs[0].runs:
        run.bold = True

cronograma = [
    ('Planificacion', '1', 'Definicion de requerimientos y plan de proyecto'),
    ('Analisis', '2-5', 'Requerimientos funcionales, casos de uso'),
    ('Diseno', '5-6', 'Wireframes, mockups, modelo de base de datos'),
    ('Desarrollo', '7-9', 'Implementacion backend y frontend'),
    ('Pruebas', '9-10', 'Pruebas unitarias, integracion, rendimiento'),
    ('Despliegue', '11-12', 'Configuracion servidor, documentacion'),
    ('Mantenimiento', '12-13', 'Soporte tecnico y optimizacion'),
]
for i, (fase, sem, act) in enumerate(cronograma, 1):
    table.rows[i].cells[0].text = fase
    table.rows[i].cells[1].text = sem
    table.rows[i].cells[2].text = act

# === 7. PRESUPUESTO ===
doc.add_paragraph()
add_heading_1("7. Presupuesto y Financiamiento")

add_apa_paragraph(
    'A continuacion se presenta el presupuesto estimado para el desarrollo e '
    'implementacion del sistema:'
)

# Tabla de presupuesto
table = doc.add_table(rows=6, cols=2)
table.style = 'Table Grid'
table.rows[0].cells[0].text = 'Categoria'
table.rows[0].cells[1].text = 'Monto (S/)'
for run in table.rows[0].cells[0].paragraphs[0].runs:
    run.bold = True
for run in table.rows[0].cells[1].paragraphs[0].runs:
    run.bold = True

presupuesto = [
    ('Costos de Desarrollo', '8,700.00'),
    ('Costos de Infraestructura (1 ano)', '1,190.00'),
    ('Costos de Diseno y Marketing', '750.00'),
    ('Costos de Capacitacion y Soporte', '900.00'),
    ('TOTAL (incluye 10% contingencias)', '12,694.00'),
]
for i, (cat, monto) in enumerate(presupuesto, 1):
    table.rows[i].cells[0].text = cat
    table.rows[i].cells[1].text = monto
    if i == 5:  # Total en negrita
        for cell in table.rows[i].cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.bold = True

doc.add_paragraph()
add_apa_paragraph(
    'El retorno de inversion (ROI) estimado es de 8 a 12 meses, considerando un '
    'incremento esperado de ventas del 20% y una reduccion de errores del 90%.'
)

# === 8. REQUERIMIENTOS ===
doc.add_page_break()
add_heading_1("8. Analisis de Requerimientos")

add_heading_2("8.1 Requerimientos Funcionales")
add_apa_paragraph(
    'Los requerimientos funcionales del sistema son los siguientes:'
)

reqs = [
    'RF01: El sistema debe mostrar el catalogo de pizzas con imagen, nombre, descripcion y precios.',
    'RF02: El sistema debe permitir filtrar productos por categoria (Pizza, Bebida, Combo).',
    'RF03: El sistema debe mostrar precios diferenciados por tamano (Personal, Mediana, Familiar).',
    'RF04: El sistema debe permitir agregar productos al carrito de compras.',
    'RF05: El sistema debe permitir modificar la cantidad de productos en el carrito.',
    'RF06: El sistema debe calcular automaticamente el subtotal y total del carrito.',
    'RF07: El sistema debe permitir registrar datos del cliente.',
    'RF08: El sistema debe permitir seleccionar tipo de servicio y metodo de pago.',
    'RF09: El sistema debe generar un numero de pedido unico.',
    'RF10: El sistema debe permitir al administrador gestionar productos (CRUD).',
]

for req in reqs:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + req)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_paragraph()
add_heading_2("8.2 Requerimientos No Funcionales")

reqs_nf = [
    'RNF01: El sistema debe cargar en menos de 3 segundos.',
    'RNF02: El sistema debe ser responsive para dispositivos moviles.',
    'RNF03: El sistema debe funcionar en Chrome, Firefox, Safari y Edge.',
    'RNF04: El sistema debe estar disponible 99.5% del tiempo.',
    'RNF05: El sistema debe proteger datos con HTTPS y CSRF.',
]

for req in reqs_nf:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + req)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# === 9. ARQUITECTURA ===
doc.add_page_break()
add_heading_1("9. Arquitectura del Sistema")

add_heading_2("9.1 Patron de Arquitectura MTV")
add_apa_paragraph(
    'El sistema utiliza la arquitectura MTV (Model-Template-View) de Django, la cual '
    'separa la logica de negocio en tres componentes principales: Models para la '
    'definicion de datos y relaciones, Templates para la presentacion visual, y Views '
    'para el procesamiento de peticiones y logica de negocio.'
)

add_heading_2("9.2 Estructura del Proyecto")
add_apa_paragraph('La estructura de directorios del proyecto es la siguiente:', indent=False)

estructura = """la_taberna/
    la_taberna/           (Configuracion principal)
        settings.py       (Configuraciones globales)
        urls.py           (URLs principales)
    pizzeria/             (Aplicacion principal)
        models.py         (14 modelos de base de datos)
        views.py          (11 vistas)
        urls.py           (URLs de la aplicacion)
        admin.py          (Configuracion del panel admin)
        cart.py           (Logica del carrito)
    templates/            (Plantillas HTML)
        base.html
        pizzeria/         (Templates especificos)
    static/css/           (Archivos estaticos)
        style.css"""

p = doc.add_paragraph()
p.paragraph_format.left_indent = Cm(1.27)
run = p.add_run(estructura)
run.font.name = 'Courier New'
run.font.size = Pt(10)

add_heading_2("9.3 Modelos de Base de Datos")
add_apa_paragraph(
    'El sistema cuenta con 14 modelos de base de datos que permiten gestionar toda '
    'la informacion del negocio:'
)

modelos = [
    'Cliente: Almacena datos personales de los clientes.',
    'Direccion: Registra las direcciones de entrega.',
    'Telefono: Guarda los telefonos de contacto.',
    'Usuario: Gestiona usuarios con roles (Admin, Cajero, Cocinero, Repartidor).',
    'Producto: Define pizzas, bebidas y combos.',
    'TamanioPrecio: Establece precios por tamano de pizza.',
    'Pedido: Registra los pedidos con estados de seguimiento.',
    'LineaPedido: Detalla los productos de cada pedido.',
    'Pago: Almacena informacion de pagos realizados.',
    'Ingrediente: Controla el inventario de ingredientes.',
]

for modelo in modelos:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + modelo)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# === 10. FUNCIONALIDADES ===
doc.add_page_break()
add_heading_1("10. Funcionalidades del Sistema")

add_heading_2("10.1 Modulo de Catalogo")
add_apa_paragraph(
    'Este modulo permite visualizar el catalogo completo de productos, incluyendo '
    'pizzas con sus tres tamanos y precios, bebidas con presentaciones variadas, y '
    'combos promocionales. Los usuarios pueden navegar facilmente entre categorias.'
)

add_heading_2("10.2 Modulo de Carrito de Compras")
add_apa_paragraph(
    'El carrito de compras permite agregar productos seleccionando el tamano deseado, '
    'modificar cantidades, eliminar items y visualizar el calculo automatico de '
    'subtotales y total. La informacion persiste durante toda la sesion del navegador.'
)

add_heading_2("10.3 Modulo de Checkout")
add_apa_paragraph(
    'El proceso de checkout captura los datos del cliente (nombre, telefono, email), '
    'permite seleccionar el tipo de servicio (Mesa, Domicilio, Para Llevar), elegir '
    'el metodo de pago (Efectivo, Yape, Plin, Tarjeta) y agregar observaciones especiales.'
)

add_heading_2("10.4 Modulo de Administracion")
add_apa_paragraph(
    'El panel de administracion de Django permite gestionar productos con operaciones '
    'CRUD completas, visualizar y actualizar estados de pedidos, controlar el inventario '
    'de ingredientes, configurar promociones y administrar usuarios del sistema.'
)

# === 11. CONFIGURACION TECNICA ===
add_heading_1("11. Configuracion Tecnica")

add_apa_paragraph(
    'El sistema esta configurado con los siguientes parametros tecnicos:'
)

config = [
    'Idioma: es-pe (Espanol de Peru)',
    'Zona horaria: America/Lima',
    'Base de datos: SQLite3',
    'Modelo de usuario personalizado: pizzeria.Usuario',
    'Framework: Django 4.x',
]

for item in config:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + item)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_paragraph()
add_heading_2("URLs Principales del Sistema")

urls = [
    '/ - Pagina principal con pizzas destacadas y combos',
    '/menu/ - Menu completo de pizzas con precios por tamano',
    '/bebidas/ - Listado de bebidas disponibles',
    '/combos/ - Ofertas y combos especiales',
    '/carrito/ - Visualizacion del carrito de compras',
    '/checkout/ - Proceso de finalizacion del pedido',
    '/admin/ - Panel de administracion Django',
]

for url in urls:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + url)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# === 12. PLAN DE PRUEBAS ===
doc.add_page_break()
add_heading_1("12. Plan de Pruebas")

add_heading_2("12.1 Pruebas Funcionales")
add_apa_paragraph(
    'Las pruebas funcionales verifican que el sistema cumpla con los requerimientos '
    'establecidos. Se ejecutaran los siguientes casos de prueba:'
)

pruebas = [
    'PF01: Verificar carga correcta de la pagina principal.',
    'PF02: Comprobar navegacion al menu de pizzas.',
    'PF03: Validar adicion de productos al carrito.',
    'PF04: Probar modificacion de cantidades en el carrito.',
    'PF05: Verificar eliminacion de productos del carrito.',
    'PF06: Completar proceso de checkout exitosamente.',
    'PF07: Confirmar visualizacion de confirmacion de pedido.',
    'PF08: Validar acceso al panel de administracion.',
]

for prueba in pruebas:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + prueba)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_paragraph()
add_heading_2("12.2 Pruebas No Funcionales")

pruebas_nf = [
    'PNF01: Rendimiento - Tiempo de carga inferior a 3 segundos.',
    'PNF02: Usabilidad - Completar compra en menos de 5 minutos.',
    'PNF03: Responsividad - Correcta visualizacion en dispositivos moviles.',
    'PNF04: Compatibilidad - Funcionamiento en Chrome, Firefox, Safari y Edge.',
    'PNF05: Seguridad - Verificacion de tokens CSRF en formularios.',
]

for prueba in pruebas_nf:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run("• " + prueba)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# === 13. MANUAL DE INSTALACION ===
add_heading_1("13. Manual de Instalacion")

add_heading_2("Requisitos Previos")
add_apa_paragraph(
    'Para instalar y ejecutar el sistema se requiere Python 3.10 o superior, pip '
    '(gestor de paquetes de Python) y un navegador web moderno.'
)

add_heading_2("Pasos de Instalacion")
add_apa_paragraph('Ejecutar los siguientes comandos en orden:', indent=False)

pasos = [
    '1. Clonar el repositorio del proyecto.',
    '2. Crear entorno virtual: python -m venv venv',
    '3. Activar entorno virtual: venv\\Scripts\\activate (Windows)',
    '4. Instalar dependencias: pip install django',
    '5. Aplicar migraciones: python manage.py migrate',
    '6. Crear superusuario: python manage.py createsuperuser',
    '7. Poblar base de datos: python manage.py populate_db',
    '8. Ejecutar servidor: python manage.py runserver',
    '9. Acceder al sistema: http://127.0.0.1:8000/',
]

for paso in pasos:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    run = p.add_run(paso)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# === 14. CONCLUSIONES ===
doc.add_page_break()
add_heading_1("14. Conclusiones")

add_apa_paragraph(
    'El desarrollo del Sistema Web de Pedidos para la Pizzeria La Taberna representa '
    'una solucion tecnologica integral que aborda las necesidades operativas del negocio. '
    'A continuacion se presentan las principales conclusiones del proyecto:'
)

conclusiones = [
    'El sistema automatiza el proceso de toma de pedidos, eliminando los errores humanos asociados al registro manual y la comunicacion verbal.',
    'La implementacion de una interfaz web intuitiva y atractiva mejora significativamente la experiencia del cliente, facilitando la navegacion y seleccion de productos.',
    'El modulo de carrito de compras con calculo automatico de totales optimiza el proceso de compra y reduce los tiempos de atencion.',
    'El panel de administracion Django permite una gestion eficiente de productos, pedidos e inventario desde cualquier dispositivo.',
    'La disponibilidad 24/7 del sistema amplia el alcance del negocio, permitiendo recibir pedidos fuera del horario de atencion tradicional.',
    'El registro de clientes y sus pedidos proporciona informacion valiosa para estrategias de marketing y fidelizacion.',
]

for i, conclusion in enumerate(conclusiones, 1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-0.63)
    run = p.add_run(f"{i}. {conclusion}")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_paragraph()
add_apa_paragraph(
    'En conclusion, la implementacion de este sistema posicionara a La Taberna como '
    'una pizzeria moderna y competitiva en el mercado de Espinar, mejorando su '
    'eficiencia operativa y la satisfaccion de sus clientes.'
)

# === 15. REFERENCIAS ===
add_heading_1("15. Referencias")

add_apa_paragraph(
    'Las siguientes fuentes fueron consultadas durante el desarrollo del proyecto:',
    indent=False
)

referencias = [
    'Django Software Foundation. (2024). Django documentation (Version 4.2). https://docs.djangoproject.com/',
    'Python Software Foundation. (2024). Python documentation. https://www.python.org/doc/',
    'SQLite Consortium. (2024). SQLite documentation. https://www.sqlite.org/docs.html',
    'Mozilla Developer Network. (2024). MDN Web Docs. https://developer.mozilla.org/',
    'American Psychological Association. (2020). Publication manual of the American Psychological Association (7th ed.). https://apastyle.apa.org/',
]

for ref in referencias:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    run = p.add_run(ref)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# Guardar documento
doc.save(r'a:\2025 2\metodologias de desarrollo software\proyecto final\DOCUMENTACION_LA_TABERNA_APA7.docx')
print('Documento Word en formato APA7 creado exitosamente!')
