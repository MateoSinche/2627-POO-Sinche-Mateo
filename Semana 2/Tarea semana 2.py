#Definir Clase
class Computadora:
   
   #Creacion de atributos
    def __init__(self,Procesador,Almacenamiento,RAM):
        self.Procesador = Procesador
        self.Almacenamiento = Almacenamiento
        self.Ram = RAM
        self.Vendida = False


    #creaccion de metodo para vender la computadora
    def Venta(self):
        self.Vendida = True


    #Metodo para mostrar caracteristicas
    def mostrar_caracteristicas(self):
        print("Procesador: ", self.Procesador)
        print("Almacenamiento: ", self.Almacenamiento)
        print("Ram: ", self.Ram)
        print("Disponibilidad: ",not self.Vendida)


#Crear Objetos 
Computadora_economica = Computadora("Intel I3","512GB","8GB")
Computadora_media = Computadora("Intel I5","512GB NVMe 2.0","16GB")
Computadora_cara = Computadora("Intel I7","1Tb NVMe 2.0","32GB")


# Mostrar informacion
Computadora_media.mostrar_caracteristicas()

# Vender computadora media
Computadora_media.Venta()

# Mostrar nuevamente la informacion
Computadora_media.mostrar_caracteristicas()