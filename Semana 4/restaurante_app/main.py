#Importar las librerias
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

#Definir funcion principal
def main():

    #Crear el Restaurante
    restaurante = Restaurante("Hamburguesas de Hamburgo")

    #Crear menu (productos)
    hamburguesa = Producto("Hamburguesa clasica", "Comida", 3.50)
    papas = Producto("Papas fritas", "Acompanamiento", 1.50)
    cola = Producto("Cola", "Bebida", 1.25)
    jugo_coco = Producto("Jugo de coco", "Bebida", 2.00)
    jugo_natural = Producto("Jugo natural", "Bebida", 1.50)
    pizza = Producto("Pizza personal", "Comida", 5.50)
    empanada = Producto("Empanada", "Comida", 1.50)

    #Registrar menu (productos)
    restaurante.agregar_producto(hamburguesa)
    restaurante.agregar_producto(papas)
    restaurante.agregar_producto(cola)
    restaurante.agregar_producto(jugo_coco)
    restaurante.agregar_producto(jugo_natural)
    restaurante.agregar_producto(pizza)
    restaurante.agregar_producto(empanada)
     
    # Crear clientes
    cliente1 = Cliente("Carlos Perez", "carlos@gmail.com", "Efectivo")
    cliente2 = Cliente("Maria Lopez", "maria@gmail.com", "Tarjeta de credito")
    cliente3 = Cliente("Maria Lopez", "maria@gmail.com", "Tarjeta de debito")
    cliente4 = Cliente("Maria Lopez", "maria@gmail.com", "Transferencia")

    # Registrar clientes en el restaurante
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)
    restaurante.agregar_cliente(cliente3)
    restaurante.agregar_cliente(cliente4)
    
    # Mostrar la informacion del restaurante
    print(restaurante)

    # Mostrar los productos y clientes registrados
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

# Comprobar que el archivo se ejecuta directamente
if __name__ == "__main__":
    main()
