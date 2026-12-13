
# Importamos la clase Mascota desde el archivo mascota.py
from mascotas import Mascota


# Funcion para registrar una mascota
def registrar_mascota(numero):

    print("\n--- REGISTRO DE MASCOTA", numero, "---")

    # Ingreso del nombre
    nombre = input("Ingrese el nombre: ")

    # Menu de seleccion de especie
    print("\nSeleccione la especie de la mascota:")
    print("1. Canino")
    print("2. Felino")
    print("3. Otros")

    # Validacion de la especie
    while True:
        opcion = input("Seleccione una opcion (1-3): ")

        if opcion == "1":
            especie = "Canino"
            break
        elif opcion == "2":
            especie = "Felino"
            break
        elif opcion == "3":
            especie = "Otros"
            break
        else:
            print("ERROR: Opcion no valida. Intente nuevamente.")

    # Ingreso y validacion de la edad
    while True:
        try:
            edad = int(input("Ingrese la edad: "))

            if edad < 0:
                print("La edad no puede ser negativa.")
            else:
                break

        except ValueError:
            print("Error: ingrese una edad numerica.")

    # Creamos y retornamos el objeto Mascota
    return Mascota(nombre, especie, edad)


# Programa principal

print("---- SISTEMA DE GESTION DE MASCOTAS ----")

# Creamos objetos de la clase Mascota
mascota1 = registrar_mascota(1)
mascota2 = registrar_mascota(2)
mascota3 = registrar_mascota(3)

# Guardamos los objetos en una lista
mascotas = [mascota1, mascota2, mascota3]

# Mostramos la informacion de cada objeto
print("\n---- LISTADO DE MASCOTAS ----")

for mascota in mascotas:

    mascota.mostrar_informacion()
    mascota.hacer_sonido()

    print("------------------------------")

print("Total de mascotas registradas:", len(mascotas))
