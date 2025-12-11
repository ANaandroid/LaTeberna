# DOCUMENTACIÓN TÉCNICA DEL PROYECTO

---

# SISTEMA WEB DE PEDIDOS PARA PIZZERÍA "LA TABERNA"

---

## 1. NOMBRE DEL PROYECTO

**PÁGINA DE PEDIDOS PARA LA PIZZERÍA "LA TABERNA"**

Sistema web integral para la gestión de pedidos en línea de una pizzería artesanal, que permite a los clientes visualizar el menú completo, personalizar sus pedidos por tamaño, agregar productos al carrito de compras y realizar pedidos de forma digital con seguimiento en tiempo real.

---

## 2. DETALLES DE LA ORGANIZACIÓN

### 2.1 Información General

| Campo | Información |
|-------|-------------|
| **Razón Social** | Pizzería La Taberna |
| **RUC** | (Por definir) |
| **Tipo de Negocio** | Restaurante - Pizzería Artesanal |
| **Departamento** | Cusco |
| **Provincia** | Espinar |
| **Distrito** | Espinar |
| **Dirección** | Calle Leoncio Prado S/N |
| **Teléfono** | 901811662 |
| **Email** | lataberna.pizzeria@gmail.com |
| **Horario de Atención** | Lunes a Domingo: 5:00 PM - 11:00 PM |

### 2.2 Descripción del Negocio

La Pizzería "La Taberna" es un negocio familiar establecido en la ciudad de Espinar, Cusco, dedicado a la preparación de pizzas artesanales con ingredientes frescos y de alta calidad. El negocio se caracteriza por:

- **Especialización:** Pizzas artesanales con masa preparada diariamente
- **Variedad:** Amplio menú de pizzas clásicas e innovadoras
- **Tamaños:** Personal, Mediana y Familiar
- **Servicios:** Atención en mesa, para llevar y delivery
- **Complementos:** Bebidas, piteados y combos especiales

### 2.3 Misión

Ofrecer a nuestros clientes pizzas artesanales de la más alta calidad, preparadas con ingredientes frescos y el sabor tradicional que nos caracteriza, brindando una experiencia gastronómica memorable en un ambiente acogedor.

### 2.4 Visión

Ser la pizzería líder en la provincia de Espinar, reconocida por la excelencia de nuestros productos, la innovación en nuestro menú y la calidad de nuestro servicio, expandiendo nuestra marca a otras localidades de la región Cusco.

---

## 3. DESCRIPCIÓN DEL PROBLEMA

### 3.1 Situación Actual

La Pizzería "La Taberna" actualmente opera con un sistema de gestión manual que presenta las siguientes características:

- **Registro de pedidos:** Se realiza en papel o cuadernos
- **Comunicación:** Principalmente telefónica y presencial
- **Control de inventario:** Manual y esporádico
- **Gestión de clientes:** Sin base de datos organizada
- **Seguimiento de pedidos:** Visual y verbal

### 3.2 Problemática Identificada

| Problema | Descripción | Impacto |
|----------|-------------|---------|
| **Demora en atención** | Los pedidos telefónicos requieren tiempo adicional para ser registrados manualmente | Pérdida de clientes por tiempos de espera |
| **Errores en pedidos** | Confusiones en tamaños, ingredientes o cantidades por comunicación verbal | Insatisfacción del cliente, pérdidas económicas |
| **Descontrol de inventario** | No existe seguimiento automatizado del stock de ingredientes | Faltantes inesperados, compras de emergencia |
| **Pérdida de datos** | Información de clientes no almacenada para fidelización | Imposibilidad de marketing dirigido |
| **Saturación en horas pico** | Dificultad para gestionar múltiples pedidos simultáneos | Retrasos, errores, estrés del personal |
| **Alcance limitado** | Clientes no pueden ordenar fuera de horario de atención telefónica | Pérdida de ventas potenciales |
| **Falta de reportes** | No hay estadísticas de ventas, productos más vendidos | Decisiones sin base de datos |

### 3.3 Consecuencias del Problema

1. **Económicas:** Pérdida de ventas por errores, demoras y limitaciones de atención
2. **Operativas:** Sobrecarga de trabajo para el personal en horas pico
3. **Comerciales:** Imposibilidad de implementar estrategias de fidelización
4. **Competitivas:** Desventaja frente a negocios con presencia digital

### 3.4 Justificación del Proyecto

La implementación de un sistema web de pedidos permitirá:
- Automatizar el proceso de toma de pedidos
- Reducir errores humanos en la comunicación
- Ampliar el horario de recepción de pedidos (24/7)
- Mejorar la experiencia del cliente
- Generar reportes para toma de decisiones
- Fidelizar clientes mediante registro de preferencias

---

## 4. DEFINICIÓN DE OBJETIVOS

### 4.1 Objetivo General

Desarrollar e implementar un sistema web de gestión de pedidos para la Pizzería "La Taberna" que automatice el proceso de ventas, mejore la experiencia del cliente y optimice la operación interna del negocio, utilizando tecnologías modernas como Django y SQLite.

### 4.2 Objetivos Específicos

| Nº | Objetivo | Indicador de Éxito |
|:--:|----------|-------------------|
| 1 | Diseñar e implementar una interfaz web responsive y atractiva que muestre el catálogo completo de productos con imágenes, descripciones y precios diferenciados por tamaño | Interfaz funcional en dispositivos móviles y desktop |
| 2 | Desarrollar un sistema de carrito de compras con funcionalidades de agregar, modificar cantidad, eliminar productos y cálculo automático de totales | Carrito operativo con 100% de precisión en cálculos |
| 3 | Implementar un módulo de gestión de clientes que registre información personal, direcciones múltiples y teléfonos de contacto | Base de datos de clientes activa y funcional |
| 4 | Crear un sistema de seguimiento de pedidos con estados de: Carrito, Confirmado, En Preparación, Horneado, En Camino, Entregado y Cancelado | Dashboard de seguimiento operativo |
| 5 | Desarrollar un panel de administración Django para gestión de productos, categorías, ingredientes, promociones y reportes | Panel admin completamente funcional |
| 6 | Implementar un módulo de control de inventario con alertas de stock mínimo y registro de movimientos | Sistema de alertas configurado |
| 7 | Integrar múltiples métodos de pago: Efectivo, Yape, Plin, Tarjeta, Transferencia y PayPal | Todos los métodos de pago operativos |
| 8 | Desarrollar un sistema de promociones y descuentos con fechas de vigencia y aplicación automática | Promociones configurables y aplicables |

---

## 5. RECURSOS DEL PROYECTO

### 5.1 Recursos de Software

| Categoría | Nombre | Versión | Uso en el Proyecto |
|-----------|--------|---------|-------------------|
| **Lenguajes** | Python | 3.10+ | Lenguaje principal para desarrollo backend, lógica de negocio y procesamiento de datos |
| | HTML5 | 5 | Estructura semántica de las páginas web, formularios y contenido |
| | CSS3 | 3 | Estilos visuales, diseño responsive, animaciones y temas oscuros |
| | JavaScript | ES6+ | Interactividad del frontend, manejo de carrito, peticiones AJAX |
| **Frameworks** | Django | 4.x | Framework web principal: ORM, vistas, templates, admin, autenticación |
| **Base de Datos** | SQLite3 | 3.x | Almacenamiento de datos: clientes, productos, pedidos, inventario |
| **IDEs** | Visual Studio Code | Latest | Desarrollo, debugging, extensiones para Python y Django |
| | PyCharm | 2023+ | IDE alternativo especializado en Python/Django |
| **Control de Versiones** | Git | 2.40+ | Versionamiento del código fuente, ramas de desarrollo |
| | GitHub | - | Repositorio remoto, colaboración, issues, CI/CD |
| **Diseño** | draw.io | Online | Diagramas UML: clases, casos de uso, secuencia, ER |
| | Figma | Online | Diseño de prototipos, mockups, wireframes |
| | Canva | Online | Diseño de logos, banners, imágenes promocionales |
| **Testing** | Postman | Latest | Pruebas de endpoints API, colecciones de pruebas |
| | Chrome DevTools | - | Debugging frontend, pruebas responsive, network |
| **Documentación** | Markdown | - | Documentación técnica, README, guías |
| | Microsoft Word | 365 | Documentación formal del proyecto |

### 5.2 Recursos de Hardware

| Equipo | Especificaciones Mínimas | Uso |
|--------|-------------------------|-----|
| **Computadora de Desarrollo** | Procesador: Intel Core i5 / AMD Ryzen 5 o superior | Desarrollo del sistema |
| | RAM: 8 GB mínimo (16 GB recomendado) | Ejecución de IDE, servidor local, navegador |
| | Almacenamiento: 256 GB SSD | Código fuente, base de datos, respaldos |
| | Sistema Operativo: Windows 10/11, Linux o macOS | Entorno de desarrollo |
| **Servidor de Producción** | VPS con 2 vCPU, 4 GB RAM | Hosting del sistema en producción |
| | 50 GB SSD | Base de datos y archivos estáticos |
| | Ubuntu Server 22.04 LTS | Sistema operativo del servidor |
| **Red e Internet** | Conexión estable de 10 Mbps+ | Desarrollo, pruebas, despliegue |
| **Dispositivos de Prueba** | Smartphone Android/iOS | Pruebas de responsividad móvil |
| | Tablet | Pruebas de diseño tablet |

### 5.3 Recursos Humanos

| Rol | Cantidad | Responsabilidades Principales | Perfil Requerido |
|-----|:--------:|------------------------------|-----------------|
| **Jefe de Proyecto** | 1 | Planificación, cronograma, seguimiento, reportes de avance, gestión de riesgos | Experiencia en gestión de proyectos de software |
| **Analista de Sistemas** | 1 | Levantamiento de requerimientos, casos de uso, especificaciones funcionales | Conocimiento en análisis y diseño de sistemas |
| **Desarrollador Backend** | 1 | Implementación de modelos Django, vistas, lógica de negocio, APIs | Python, Django, SQL, REST |
| **Desarrollador Frontend** | 1 | Diseño e implementación de interfaces, HTML, CSS, JavaScript, UX/UI | HTML5, CSS3, JavaScript, diseño responsive |
| **Tester/QA** | 1 | Plan de pruebas, ejecución, reporte de bugs, pruebas de regresión | Testing funcional, pruebas automatizadas |
| **DBA** | 1 | Diseño de base de datos, optimización, backups, integridad de datos | SQL, SQLite, modelado de datos |

---

## 6. CRONOGRAMA DE ACTIVIDADES (13 SEMANAS)

### 6.1 Diagrama de Gantt

| Fase | Actividad | Responsable | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | S10 | S11 | S12 | S13 |
|------|-----------|-------------|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:---:|:---:|:---:|:---:|
| **PLANIFICACIÓN** | Definición de requerimientos | Analista | ██ | | | | | | | | | | | | |
| | Creación del plan de proyecto | Jefe de Proyecto | ██ | | | | | | | | | | | | |
| | Definición de alcance y entregables | Jefe de Proyecto | ██ | | | | | | | | | | | | |
| **ANÁLISIS** | Requerimientos funcionales | Analista | | ██ | ██ | | | | | | | | | | |
| | Requisitos no funcionales | Analista | | ██ | | | | | | | | | | | |
| | Modelo de casos de uso | Analista | | | ██ | ██ | | | | | | | | | |
| | Especificación de casos de uso | Analista | | | | ██ | ██ | | | | | | | | |
| | Diagrama de actividades | Analista | | | | | ██ | | | | | | | | |
| **DISEÑO** | Diseño de navegación | Frontend | | | | | ██ | | | | | | | | |
| | Wireframes y mockups | Frontend | | | | | ██ | ██ | | | | | | | |
| | Diseño interfaz gráfica | Frontend | | | | | | ██ | | | | | | | |
| | Diagrama de clases | DBA | | | | | | ██ | | | | | | | |
| | Modelo Entidad-Relación | DBA | | | | | | ██ | | | | | | | |
| | Diseño de bases de datos | DBA | | | | | | ██ | | | | | | | |
| **DESARROLLO** | Configuración del entorno | Backend | | | | | | | ██ | | | | | | |
| | Desarrollo de modelos Django | Backend | | | | | | | ██ | ██ | | | | | |
| | Desarrollo frontend (templates) | Frontend | | | | | | | ██ | ██ | | | | | |
| | Desarrollo backend (views) | Backend | | | | | | | | ██ | ██ | | | | |
| | Sistema de carrito | Backend | | | | | | | | ██ | | | | | |
| | Integración con base de datos | DBA | | | | | | | | ██ | ██ | | | | |
| | Panel de administración | Backend | | | | | | | | | ██ | | | | |
| **PRUEBAS** | Pruebas unitarias | Tester | | | | | | | | | ██ | ██ | | | |
| | Pruebas de integración | Tester | | | | | | | | | | ██ | | | |
| | Pruebas de rendimiento | Tester | | | | | | | | | | ██ | | | |
| | Pruebas de seguridad | Tester | | | | | | | | | | ██ | | | |
| | Pruebas de usabilidad | Tester | | | | | | | | | | ██ | | | |
| | Corrección de bugs | Backend/Frontend | | | | | | | | | | ██ | | | |
| **DESPLIEGUE** | Configuración servidor producción | Backend | | | | | | | | | | | ██ | | |
| | Migración de datos | DBA | | | | | | | | | | | ██ | | |
| | Lanzamiento controlado | Jefe de Proyecto | | | | | | | | | | | ██ | | |
| | Manual de usuario | Analista | | | | | | | | | | | ██ | ██ | |
| | Capacitación del personal | Jefe de Proyecto | | | | | | | | | | | | ██ | |
| | Documentación final | Analista | | | | | | | | | | | | ██ | |
| **MANTENIMIENTO** | Soporte técnico inicial | Backend | | | | | | | | | | | | ██ | ██ |
| | Actualizaciones periódicas | Backend | | | | | | | | | | | | | ██ |
| | Optimización continua | Backend | | | | | | | | | | | | | ██ |
| | Configuración de backups | DBA | | | | | | | | | | | | ██ | ██ |
| | Evaluación de rendimiento | Tester | | | | | | | | | | | | | ██ |

### 6.2 Hitos del Proyecto

| Hito | Semana | Entregable |
|------|:------:|------------|
| Kick-off del proyecto | S1 | Plan de proyecto aprobado |
| Análisis completado | S5 | Documento de requerimientos y casos de uso |
| Diseño aprobado | S6 | Prototipos y modelo de base de datos |
| Primera versión funcional | S9 | Sistema con funcionalidades básicas |
| Pruebas completadas | S10 | Reporte de pruebas, bugs corregidos |
| Despliegue a producción | S11 | Sistema en línea |
| Cierre del proyecto | S13 | Documentación final, sistema estable |

---

## 7. PRESUPUESTO Y FINANCIAMIENTO

### 7.1 Presupuesto Detallado

#### 7.1.1 Costos de Desarrollo

| Nº | Descripción | Cantidad | Costo Unitario (S/) | Costo Total (S/) |
|:--:|-------------|:--------:|:-------------------:|:----------------:|
| 1 | Desarrollo Backend (3 meses) | 1 | 1,500.00/mes | 4,500.00 |
| 2 | Desarrollo Frontend (2 meses) | 1 | 1,200.00/mes | 2,400.00 |
| 3 | Análisis y Diseño (1 mes) | 1 | 1,000.00 | 1,000.00 |
| 4 | Pruebas y QA (1 mes) | 1 | 800.00 | 800.00 |
| | **Subtotal Desarrollo** | | | **8,700.00** |

#### 7.1.2 Costos de Infraestructura (Primer Año)

| Nº | Descripción | Cantidad | Costo Unitario (S/) | Costo Total (S/) |
|:--:|-------------|:--------:|:-------------------:|:----------------:|
| 5 | Dominio web (.com) | 1 año | 50.00 | 50.00 |
| 6 | Hosting VPS básico | 12 meses | 80.00/mes | 960.00 |
| 7 | Certificado SSL | 1 año | 0.00 | 0.00 (Let's Encrypt) |
| 8 | Servicio de email corporativo | 12 meses | 15.00/mes | 180.00 |
| | **Subtotal Infraestructura** | | | **1,190.00** |

#### 7.1.3 Costos de Diseño y Marketing

| Nº | Descripción | Cantidad | Costo Unitario (S/) | Costo Total (S/) |
|:--:|-------------|:--------:|:-------------------:|:----------------:|
| 9 | Diseño de logo profesional | 1 | 300.00 | 300.00 |
| 10 | Diseño de banners y gráficos | 5 | 50.00 | 250.00 |
| 11 | Fotografía de productos | 1 sesión | 200.00 | 200.00 |
| | **Subtotal Diseño** | | | **750.00** |

#### 7.1.4 Costos de Capacitación y Soporte

| Nº | Descripción | Cantidad | Costo Unitario (S/) | Costo Total (S/) |
|:--:|-------------|:--------:|:-------------------:|:----------------:|
| 12 | Capacitación al personal | 2 sesiones | 100.00 | 200.00 |
| 13 | Manual de usuario impreso | 5 | 20.00 | 100.00 |
| 14 | Soporte técnico (3 meses) | 3 meses | 200.00/mes | 600.00 |
| | **Subtotal Capacitación** | | | **900.00** |

#### 7.1.5 Resumen de Presupuesto

| Categoría | Monto (S/) |
|-----------|:----------:|
| Costos de Desarrollo | 8,700.00 |
| Costos de Infraestructura | 1,190.00 |
| Costos de Diseño y Marketing | 750.00 |
| Costos de Capacitación y Soporte | 900.00 |
| **Subtotal** | **11,540.00** |
| Contingencias (10%) | 1,154.00 |
| **TOTAL GENERAL** | **S/ 12,694.00** |

### 7.2 Fuente de Financiamiento

| Fuente | Monto (S/) | Porcentaje |
|--------|:----------:|:----------:|
| Inversión propia del propietario | 10,000.00 | 78.8% |
| Préstamo bancario (opcional) | 2,694.00 | 21.2% |
| **Total** | **12,694.00** | **100%** |

### 7.3 Retorno de Inversión (ROI)

**Beneficios Esperados:**
- Incremento de ventas por pedidos en línea: +20%
- Reducción de errores en pedidos: -90%
- Ahorro en tiempo de atención: 30 min/día
- Fidelización de clientes: +15%

**ROI Estimado:** 8-12 meses

---

## 8. ANÁLISIS DE REQUERIMIENTOS

### 8.1 Requerimientos Funcionales

| ID | Requerimiento | Prioridad | Módulo |
|:--:|---------------|:---------:|--------|
| RF01 | El sistema debe mostrar el catálogo de pizzas con imagen, nombre, descripción y precios | Alta | Catálogo |
| RF02 | El sistema debe permitir filtrar productos por categoría (Pizza, Bebida, Combo) | Media | Catálogo |
| RF03 | El sistema debe mostrar precios diferenciados por tamaño (Personal, Mediana, Familiar) | Alta | Catálogo |
| RF04 | El sistema debe permitir agregar productos al carrito de compras | Alta | Carrito |
| RF05 | El sistema debe permitir modificar la cantidad de productos en el carrito | Alta | Carrito |
| RF06 | El sistema debe permitir eliminar productos del carrito | Alta | Carrito |
| RF07 | El sistema debe calcular automáticamente el subtotal y total del carrito | Alta | Carrito |
| RF08 | El sistema debe permitir registrar datos del cliente (nombre, teléfono, dirección) | Alta | Checkout |
| RF09 | El sistema debe permitir seleccionar tipo de servicio (Mesa, Domicilio, Para Llevar) | Alta | Checkout |
| RF10 | El sistema debe permitir seleccionar método de pago | Alta | Checkout |
| RF11 | El sistema debe generar un número de pedido único | Alta | Pedidos |
| RF12 | El sistema debe permitir agregar observaciones al pedido | Media | Pedidos |
| RF13 | El sistema debe mostrar confirmación del pedido con resumen | Alta | Pedidos |
| RF14 | El sistema debe permitir al administrador gestionar productos (CRUD) | Alta | Admin |
| RF15 | El sistema debe permitir al administrador ver y actualizar estados de pedidos | Alta | Admin |
| RF16 | El sistema debe controlar el inventario de ingredientes | Media | Inventario |
| RF17 | El sistema debe generar alertas cuando el stock esté bajo | Media | Inventario |
| RF18 | El sistema debe permitir configurar promociones con fechas de vigencia | Baja | Promociones |
| RF19 | El sistema debe registrar historial de pedidos por cliente | Media | Clientes |
| RF20 | El sistema debe permitir múltiples direcciones por cliente | Baja | Clientes |

### 8.2 Requerimientos No Funcionales

| ID | Requerimiento | Categoría | Métrica |
|:--:|---------------|-----------|---------|
| RNF01 | El sistema debe cargar en menos de 3 segundos | Rendimiento | Tiempo de carga < 3s |
| RNF02 | El sistema debe ser responsive para dispositivos móviles | Usabilidad | Compatibilidad 100% |
| RNF03 | El sistema debe funcionar en Chrome, Firefox, Safari y Edge | Compatibilidad | 4 navegadores |
| RNF04 | El sistema debe estar disponible 99.5% del tiempo | Disponibilidad | Uptime 99.5% |
| RNF05 | El sistema debe proteger datos sensibles con encriptación | Seguridad | HTTPS, CSRF |
| RNF06 | El sistema debe ser intuitivo sin necesidad de capacitación extensa | Usabilidad | Aprendizaje < 30 min |
| RNF07 | El sistema debe soportar al menos 50 usuarios concurrentes | Escalabilidad | 50 conexiones |
| RNF08 | El sistema debe realizar backups automáticos diarios | Confiabilidad | Backup diario |
| RNF09 | El sistema debe tener un diseño atractivo acorde a la marca | Apariencia | Tema oscuro/pizza |
| RNF10 | El código debe estar documentado y ser mantenible | Mantenibilidad | Comentarios, PEP8 |

---

## 9. ARQUITECTURA DEL SISTEMA

### 9.1 Arquitectura General (MTV - Model Template View)

```
┌─────────────────────────────────────────────────────────────┐
│                      CLIENTE (NAVEGADOR)                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  HTML/CSS   │  │ JavaScript  │  │   Peticiones HTTP   │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTP Request/Response
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    SERVIDOR DJANGO                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                    URLs (urls.py)                    │    │
│  │   Enrutamiento de peticiones a las vistas           │    │
│  └──────────────────────────┬──────────────────────────┘    │
│                             ▼                                │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                   VIEWS (views.py)                   │    │
│  │   Lógica de negocio, procesamiento de datos         │    │
│  │   • home()        • menu()         • bebidas()      │    │
│  │   • combos()      • cart_view()    • add_to_cart()  │    │
│  │   • checkout()    • order_confirmation()            │    │
│  └──────────────────────────┬──────────────────────────┘    │
│            ┌────────────────┴────────────────┐               │
│            ▼                                 ▼               │
│  ┌─────────────────────┐      ┌─────────────────────────┐   │
│  │  MODELS (models.py) │      │  TEMPLATES (*.html)      │   │
│  │  ├── Cliente        │      │  ├── base.html           │   │
│  │  ├── Producto       │      │  ├── home.html           │   │
│  │  ├── Pedido         │      │  ├── menu.html           │   │
│  │  ├── LineaPedido    │      │  ├── bebidas.html        │   │
│  │  ├── Ingrediente    │      │  ├── combos.html         │   │
│  │  └── Pago           │      │  ├── cart.html           │   │
│  └──────────┬──────────┘      │  ├── checkout.html       │   │
│             │ ORM             │  └── order_confirmation  │   │
│             ▼                 └─────────────────────────┘   │
│  ┌─────────────────────┐                                     │
│  │   BASE DE DATOS     │                                     │
│  │   (SQLite3)         │                                     │
│  │   db.sqlite3        │                                     │
│  └─────────────────────┘                                     │
└─────────────────────────────────────────────────────────────┘
```

### 9.2 Estructura del Proyecto

```
la_taberna/                          # Directorio raíz del proyecto
│
├── la_taberna/                      # Configuración principal Django
│   ├── __init__.py
│   ├── settings.py                  # Configuraciones globales
│   ├── urls.py                      # URLs principales
│   ├── wsgi.py                      # Configuración WSGI
│   └── asgi.py                      # Configuración ASGI
│
├── pizzeria/                        # Aplicación principal
│   ├── __init__.py
│   ├── admin.py                     # Configuración panel admin
│   ├── apps.py                      # Configuración de la app
│   ├── cart.py                      # Clase Cart (carrito de sesión)
│   ├── context_processors.py        # Procesadores de contexto
│   ├── forms.py                     # Formularios Django
│   ├── models.py                    # Modelos de base de datos (14)
│   ├── urls.py                      # URLs de la aplicación
│   ├── views.py                     # Vistas (11 funciones)
│   ├── migrations/                  # Migraciones de BD
│   └── management/
│       └── commands/
│           └── populate_db.py       # Comando para poblar datos
│
├── templates/                       # Plantillas HTML
│   ├── base.html                    # Template base con header/footer
│   └── pizzeria/
│       ├── home.html                # Página principal
│       ├── menu.html                # Menú de pizzas
│       ├── bebidas.html             # Listado de bebidas
│       ├── combos.html              # Combos y ofertas
│       ├── cart.html                # Carrito de compras
│       ├── checkout.html            # Proceso de pago
│       └── order_confirmation.html  # Confirmación de pedido
│
├── static/                          # Archivos estáticos
│   └── css/
│       └── style.css                # Estilos CSS personalizados
│
├── db.sqlite3                       # Base de datos SQLite
├── manage.py                        # Script de gestión Django
└── requirements.txt                 # Dependencias del proyecto
```

### 9.3 Diagrama de Base de Datos (Modelo Entidad-Relación)

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│    CLIENTE      │       │    DIRECCION    │       │    TELEFONO     │
├─────────────────┤       ├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │       │ id (PK)         │
│ nombre          │  │    │ cliente_id (FK) │◄──────│ cliente_id (FK) │◄─┐
│ apellidos       │  └───►│ alias           │       │ numero          │  │
│ email           │       │ calle           │       │ tipo            │  │
│ fecha_registro  │       │ numero          │       └─────────────────┘  │
└─────────────────┘       │ ciudad          │                            │
         │                │ codigo_postal   │                            │
         │                │ predeterminada  │                            │
         │                └─────────────────┘                            │
         │                                                               │
         ▼                                                               │
┌─────────────────┐                                                      │
│    PEDIDO       │◄─────────────────────────────────────────────────────┘
├─────────────────┤       ┌─────────────────┐       ┌─────────────────┐
│ id (PK)         │       │  LINEA_PEDIDO   │       │    PRODUCTO     │
│ cliente_id (FK) │       ├─────────────────┤       ├─────────────────┤
│ direccion_id    │       │ id (PK)         │       │ id (PK)         │
│ fecha_hora      │──────►│ pedido_id (FK)  │       │ nombre          │
│ estado          │       │ producto_id (FK)│◄──────│ descripcion     │
│ tipo_servicio   │       │ tamanio         │       │ tipo            │
│ cajero_id       │       │ cantidad        │       │ precio_base     │
│ cocinero_id     │       │ precio_unitario │       │ activo          │
│ repartidor_id   │       │ subtotal        │       │ imagen_url      │
│ observaciones   │       │ notas           │       └────────┬────────┘
│ total           │       └─────────────────┘                │
└────────┬────────┘                                          │
         │                                                   ▼
         ▼                                         ┌─────────────────┐
┌─────────────────┐                                │ TAMANIO_PRECIO  │
│      PAGO       │                                ├─────────────────┤
├─────────────────┤                                │ id (PK)         │
│ pedido_id (PK)  │                                │ producto_id (FK)│
│ forma_pago      │                                │ tamanio         │
│ importe         │                                │ precio          │
│ propina         │                                └─────────────────┘
│ fecha_hora      │
│ estado          │       ┌─────────────────┐       ┌─────────────────┐
│ referencia_ext  │       │   INGREDIENTE   │       │   PROVEEDOR     │
└─────────────────┘       ├─────────────────┤       ├─────────────────┤
                          │ id (PK)         │       │ id (PK)         │
                          │ nombre          │◄──────│ nombre          │
                          │ unidad          │       │ telefono        │
                          │ stock_actual    │       │ email           │
                          │ stock_minimo    │       │ direccion       │
                          │ proveedor_id(FK)│       └─────────────────┘
                          └─────────────────┘
```

### 9.4 Modelos de Base de Datos

| Modelo | Campos Principales | Descripción |
|--------|-------------------|-------------|
| **Cliente** | id, nombre, apellidos, email, fecha_registro | Clientes registrados en el sistema |
| **Direccion** | id, cliente_id, alias, calle, numero, ciudad, predeterminada | Direcciones de entrega de clientes |
| **Telefono** | id, cliente_id, numero, tipo | Teléfonos de contacto (Móvil, Fijo, Trabajo) |
| **Usuario** | id, username, rol, activo | Usuarios del sistema (Admin, Cajero, Cocinero, Repartidor) |
| **Proveedor** | id, nombre, telefono, email, direccion | Proveedores de ingredientes |
| **Ingrediente** | id, nombre, unidad, stock_actual, stock_minimo, proveedor_id | Ingredientes con control de inventario |
| **Producto** | id, nombre, descripcion, tipo, precio_base, activo, imagen_url | Productos: Pizza, Bebida, Combo, Complemento |
| **TamanioPrecio** | id, producto_id, tamanio, precio | Precios por tamaño (Personal, Mediana, Familiar) |
| **PizzaIngrediente** | id, producto_id, ingrediente_id, cantidad, es_extra | Relación pizza-ingredientes |
| **Promocion** | id, nombre, tipo_descuento, valor, fecha_inicio, fecha_fin | Promociones y descuentos |
| **Pedido** | id, cliente_id, fecha_hora, estado, tipo_servicio, total | Pedidos con 7 estados de seguimiento |
| **LineaPedido** | id, pedido_id, producto_id, tamanio, cantidad, precio_unitario | Detalle de productos por pedido |
| **Pago** | pedido_id, forma_pago, importe, propina, estado | Pagos (Efectivo, Yape, Plin, Tarjeta) |
| **MovimientoInventario** | id, ingrediente_id, tipo, cantidad, fecha, motivo | Control de entradas/salidas de stock |

---

## 10. FUNCIONALIDADES DEL SISTEMA

### 10.1 Módulo de Catálogo

| Funcionalidad | Descripción |
|---------------|-------------|
| Listado de Pizzas | Muestra todas las pizzas activas con imagen, nombre y descripción |
| Precios por Tamaño | Cada pizza muestra precios para Personal, Mediana y Familiar |
| Listado de Bebidas | Muestra bebidas disponibles con precio único |
| Listado de Combos | Muestra ofertas y combos especiales |
| Filtro por Categoría | Permite filtrar productos por tipo |

### 10.2 Módulo de Carrito

| Funcionalidad | Descripción |
|---------------|-------------|
| Agregar Producto | Añade producto al carrito con tamaño y cantidad |
| Actualizar Cantidad | Modifica la cantidad de un producto en el carrito |
| Eliminar Producto | Quita un producto específico del carrito |
| Cálculo de Totales | Calcula automáticamente subtotales y total |
| Persistencia en Sesión | El carrito se mantiene durante la sesión del navegador |

### 10.3 Módulo de Checkout

| Funcionalidad | Descripción |
|---------------|-------------|
| Formulario de Cliente | Captura nombre, apellidos, email y teléfono |
| Selección de Servicio | Mesa, Domicilio o Para Llevar |
| Selección de Pago | Efectivo, Yape, Plin, Tarjeta, Transferencia |
| Observaciones | Campo para notas especiales del pedido |
| Confirmación | Genera pedido y muestra resumen con número de orden |

### 10.4 Módulo de Administración

| Funcionalidad | Descripción |
|---------------|-------------|
| Gestión de Productos | CRUD completo de pizzas, bebidas y combos |
| Gestión de Clientes | Visualización y edición de datos de clientes |
| Gestión de Pedidos | Lista de pedidos con filtros y actualización de estados |
| Control de Inventario | Registro de ingredientes y movimientos de stock |
| Gestión de Promociones | Crear y administrar promociones con fechas |
| Gestión de Usuarios | Administrar usuarios del sistema por rol |

---

## 11. CONFIGURACIÓN TÉCNICA

### 11.1 Configuraciones de Django (settings.py)

```python
# Idioma y zona horaria
LANGUAGE_CODE = 'es-pe'
TIME_ZONE = 'America/Lima'

# Base de datos
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Modelo de usuario personalizado
AUTH_USER_MODEL = 'pizzeria.Usuario'

# Aplicaciones instaladas
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'pizzeria',
]
```

### 11.2 URLs Principales

| URL | Vista | Descripción |
|-----|-------|-------------|
| `/` | home | Página principal |
| `/menu/` | menu | Menú de pizzas |
| `/bebidas/` | bebidas | Listado de bebidas |
| `/combos/` | combos | Combos y ofertas |
| `/carrito/` | cart_view | Ver carrito |
| `/carrito/agregar/` | add_to_cart | Agregar al carrito |
| `/carrito/eliminar/` | remove_from_cart | Eliminar del carrito |
| `/carrito/actualizar/` | update_cart | Actualizar cantidad |
| `/checkout/` | checkout | Proceso de pago |
| `/pedido/<id>/` | order_confirmation | Confirmación |
| `/admin/` | Django Admin | Panel de administración |

---

## 12. PLAN DE PRUEBAS

### 12.1 Pruebas Funcionales

| ID | Caso de Prueba | Resultado Esperado | Estado |
|:--:|----------------|-------------------|:------:|
| PF01 | Visualizar página principal | Carga correctamente con pizzas destacadas | ⬜ |
| PF02 | Navegar al menú de pizzas | Muestra todas las pizzas con precios | ⬜ |
| PF03 | Agregar pizza al carrito | Producto aparece en carrito con cantidad correcta | ⬜ |
| PF04 | Modificar cantidad en carrito | Total se actualiza correctamente | ⬜ |
| PF05 | Eliminar producto del carrito | Producto desaparece y total se recalcula | ⬜ |
| PF06 | Completar checkout | Pedido creado con número único | ⬜ |
| PF07 | Ver confirmación de pedido | Muestra resumen completo del pedido | ⬜ |
| PF08 | Acceder al panel admin | Login exitoso para administradores | ⬜ |
| PF09 | Crear nuevo producto | Producto guardado en base de datos | ⬜ |
| PF10 | Actualizar estado de pedido | Estado cambia correctamente | ⬜ |

### 12.2 Pruebas No Funcionales

| ID | Tipo | Descripción | Criterio de Aceptación |
|:--:|------|-------------|----------------------|
| PNF01 | Rendimiento | Tiempo de carga de página principal | < 3 segundos |
| PNF02 | Usabilidad | Navegación intuitiva | Usuario completa compra en < 5 min |
| PNF03 | Responsividad | Visualización en móvil | Layout correcto en 320px+ |
| PNF04 | Compatibilidad | Funcionamiento en navegadores | Chrome, Firefox, Safari, Edge |
| PNF05 | Seguridad | Protección CSRF | Token presente en formularios |

---

## 13. MANUAL DE INSTALACIÓN

### 13.1 Requisitos Previos

- Python 3.10 o superior
- pip (gestor de paquetes de Python)
- Navegador web moderno

### 13.2 Pasos de Instalación

```bash
# 1. Clonar el repositorio
git clone [URL_DEL_REPOSITORIO]
cd la_taberna

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Instalar dependencias
pip install django

# 5. Aplicar migraciones
python manage.py migrate

# 6. Crear superusuario
python manage.py createsuperuser

# 7. Poblar base de datos (opcional)
python manage.py populate_db

# 8. Ejecutar servidor de desarrollo
python manage.py runserver

# 9. Acceder al sistema
# Frontend: http://127.0.0.1:8000/
# Admin: http://127.0.0.1:8000/admin/
```

---

## 14. CONCLUSIONES

El desarrollo del Sistema Web de Pedidos para la Pizzería "La Taberna" representa una solución integral que:

1. **Automatiza** el proceso de toma de pedidos, reduciendo errores humanos
2. **Mejora** la experiencia del cliente con una interfaz intuitiva y atractiva
3. **Optimiza** la gestión interna con control de inventario y seguimiento de pedidos
4. **Amplía** el alcance del negocio permitiendo pedidos 24/7
5. **Proporciona** información valiosa para la toma de decisiones gerenciales

La implementación de este sistema posicionará a "La Taberna" como una pizzería moderna y competitiva en el mercado de Espinar.

---

## 15. REFERENCIAS

- Django Documentation: https://docs.djangoproject.com/
- Python.org: https://www.python.org/
- SQLite: https://www.sqlite.org/
- MDN Web Docs: https://developer.mozilla.org/

---

**Elaborado por:** [Nombre del Estudiante]  
**Curso:** Metodologías de Desarrollo de Software  
**Fecha:** Diciembre 2025  
**Versión:** 2.0
