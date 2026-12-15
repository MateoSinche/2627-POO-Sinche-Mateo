#Se define la clase "Restaurante"
class Restaurante:
    #Se definen los atributos de restaurante y se crean listas para almecnar lo productos creados.
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    #Se agrega objetos a la lista "productos"
    def agregar_producto(self, producto):
        self.productos.append(producto)

    #Se agrega objetos a la lista de "clientes"
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    #Recorre y muestra los productos registrados
    def mostrar_productos(self):
        print("\n===== MENU DEL RESTAURANTE =====")

        for producto in self.productos:
            print(producto)

    #Recorre y muestra los clientes registrados
    def mostrar_clientes(self):
        print("\n===== CLIENTES REGISTRADOS =====")

        for cliente in self.clientes:
            print(cliente)
    #Devuelve la informacion como tecto
    def __str__(self):
        return f"Restaurante: {self.nombre}"
