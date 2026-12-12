# Creacion de lista
mascotas = []

# Crear variable de control
continuar = "s"

# Ciclo principal del programa
while continuar.lower() == "s":

    print("\n--- REGISTRO DE MASCOTAS ---")

    # Ingreso del nombre
    nombre = input("Ingrese el nombre: ")

    # Ingreso y validacion de la especie


    # Mostramos el menu de opciones disponibles.

    print("\nSeleccione la especie de la mascota:")
    print("1. Canino")
    print("2. Felino")
    print("3. Otros")

    # Repetimos la solicitud hasta recibir una opcion valida.

    while True:

        # Solicitamos la seleccion del usuario.
        especie = input("Seleccione una opcion (1-3): ")

        # Evaluamos la opcion seleccionada.
        if especie == "1":

            especie = "Canino"
            break

        elif especie == "2":

            especie = "Felino"
            break

        elif especie == "3":

            especie = "Otros"
            break

        else:

            print("ERROR: Opcion no valida. Intente nuevamente.")
            continue

    # Ingreso y validación de la edad
    while True:
        try:
            edad = int(input("Ingrese la edad: "))

            if edad < 0:
                    print("La edad no puede ser negativa.")
            else:
                break

        except ValueError:
            print("Error: ingrese una edad numérica.")

    # Creacion del diccionario
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

    # Guardar en la lista
    mascotas.append(mascota)

    print("\nMascota registrada correctamente.")

    # Pregunta de Control
    continuar = input("¿Desea registrar otra mascota? (s/n): ")


# Mostrar todos los registros
print("\n===== LISTADO DE MASCOTAS =====")

for mascota in mascotas:

    print("Nombre:", mascota["nombre"])
    print("Especie:", mascota["especie"])
    print("Edad:", mascota["edad"])
    print("------------------------------")

print("Total de mascotas registradas:", len(mascotas))