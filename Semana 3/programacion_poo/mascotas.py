
# Clase Mascota
class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

    # Metodo para mostrar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie == "Canino":
            print("Sonido: ¡Guau, guau!")
        elif self.especie == "Felino":
            print("Sonido: ¡Miau!")
        else:
            print("Sonido: La mascota hace un sonido.")
