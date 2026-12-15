#Se define la clase "Producto"
class Producto:

    #Constructor. Se define los atributos
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        
    #Se define el resultado mostrado para que sea texto
    def __str__(self):
        return f"{self.nombre} - {self.categoria} - ${self.precio:.2f}"
