# Hamburguesas de Hamburgo – Sistema de Gestión de Restaurante

## DATOS DEL ESTUDIANTE

- **NOMBRES Y APELLIDOS:** Mateo Esteban Sinche Morales
- **ASIGNATURA:** Programación Orientada a Objetos
- **PARALELO:** B

---

## 1. DESCRIPCIÓN DEL PROYECTO

El presente proyecto consiste en desarrollar un programa en Python para representar un restaurante de comida rápida denominado **Hamburguesas de Hamburgo**.

El sistema permite registrar y mostrar información de los productos disponibles en el restaurante, así como almacenar los datos de sus clientes.

Para su desarrollo se aplican los conceptos fundamentales de Programación Orientada a Objetos (POO), mediante la creación de clases, objetos, atributos, constructores y métodos. Además, se utiliza una estructura modular que permite organizar el código en diferentes archivos y separar las responsabilidades de cada clase.

## 2. OBJETIVO DEL PROYECTO

Aplicar los conocimientos adquiridos en Programación Orientada a Objetos mediante el desarrollo de un sistema básico de gestión de restaurante, utilizando clases, constructores, atributos, métodos e importaciones para organizar el código de manera modular.

## 3. FUNCIONALIDADES DEL SISTEMA

El programa cuenta con las siguientes funcionalidades:

- **Gestión de productos:** permite representar alimentos y bebidas mediante su nombre, categoría y precio.
- **Gestión de clientes:** permite almacenar el nombre, correo electrónico y método de pago de cada cliente.
- **Métodos de pago:** contempla efectivo, tarjeta de crédito, tarjeta de débito y transferencia.
- **Registro de información:** permite agregar productos y clientes a las listas administradas por el restaurante.
- **Visualización de información:** muestra en consola el menú de productos y los clientes registrados.

### Productos incluidos

El restaurante cuenta con los siguientes productos de ejemplo:

| Producto | Categoría | Precio |
| Hamburguesa clásica | Comida | $3.50 |
| Papas fritas | Acompañamiento | $1.50 |
| Cola | Bebida | $1.25 |
| Jugo de coco | Bebida | $2.00 |
| Jugo natural | Bebida | $1.50 |
| Pizza personal | Comida | $5.50 |
| Empanada | Comida | $1.50 |

## 4. ESTRUCTURA DEL PROYECTO

El proyecto se encuentra organizado mediante la siguiente estructura de carpetas y archivos:

```text
Semana 4/
│
└── restaurante_app/
    │
    ├── modelos/
    │   ├── producto.py
    │   └── cliente.py
    │
    ├── servicios/
    │   └── restaurante.py
    │
    └── main.py
```

### Descripción de los archivos

**modelos/producto.py**

Contiene la clase `Producto`, encargada de representar los alimentos y bebidas del restaurante. Define los atributos nombre, categoría y precio, además del constructor y el método `__str__()` para mostrar la información del producto.

**modelos/cliente.py**

Contiene la clase `Cliente`, que representa a las personas que consumen en el restaurante. Almacena el nombre, correo electrónico y método de pago de cada cliente.

**servicios/restaurante.py**

Contiene la clase `Restaurante`, encargada de administrar las listas de productos y clientes. Incluye métodos para agregar y mostrar la información registrada.

**main.py**

Es el archivo principal del programa. Contiene la función `main()`, donde se importan las clases, se crean los objetos, se registran los productos y clientes y se ejecutan los métodos para mostrar la información en consola.

## 5. TECNOLOGÍAS UTILIZADAS

- **Lenguaje de programación:** Python 3.14.
- **Entorno de desarrollo:** Visual Studio Code.

## 6. CONCEPTOS DE PROGRAMACIÓN ORIENTADA A OBJETOS APLICADOS

Durante el desarrollo del proyecto se aplicaron los siguientes conceptos:

- **Clases:** permiten definir la estructura y características de los productos, clientes y restaurante.
- **Objetos:** representan las instancias creadas a partir de las clases.
- **Atributos:** almacenan las características y datos de cada objeto.
- **Constructores:** mediante el método `__init__()` se inicializan los atributos al crear los objetos.
- **Métodos:** permiten definir las acciones y comportamientos de cada clase.
- **Método `__str__()`:** permite representar los objetos mediante una cadena de texto para facilitar la visualización de su información.
- **Modularidad:** permite distribuir el código en diferentes archivos, facilitando su organización, comprensión y mantenimiento.
- **Importaciones:** permiten utilizar las clases definidas en otros módulos del proyecto.

## 7. REFLEXIÓN SOBRE LA MODULARIZACIÓN DEL SOFTWARE

La modularización del software es importante porque permite organizar el código y separar las responsabilidades de cada clase y archivo. Esto facilita la comprensión, el mantenimiento y la modificación del programa. Además, en caso de presentar algún problema, es más sencillo identificar en qué módulo se encuentra, aislarlo y resolverlo sin tener que revisar o modificar todo el proyecto. De esta manera, trabajar de forma modular permite desarrollar programas más ordenados y fáciles de mantener.