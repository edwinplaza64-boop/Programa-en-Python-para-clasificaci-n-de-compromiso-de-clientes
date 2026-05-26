print("===================================")
print(" Edwin Alexander Rojas Duarte")
print(" Ingeniería Electrónica")
print(" Fase 5 - Evaluación Final POA")
print("===================================")

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Ciclo para ingresar datos de clientes
for i in range(3):

    print("\n========================")
    print("      CLIENTE", i + 1)
    print("========================")

    id_cliente = input("Ingrese ID del cliente: ")

    # VALIDACIÓN: no avanza hasta que esté correcto
    while True:
        try:
            duracion = int(input("Ingrese duración en segundos: "))
            clics = int(input("Ingrese cantidad de clics: "))
            break  # si todo está bien, sale del bucle
        except ValueError:
            print("❌ Error: debe ingresar SOLO números. Intente de nuevo.\n")

    clasificacion = clasificar_compromiso(duracion, clics)

    print("\nRESULTADO FINAL")
    print("Cliente:", id_cliente)
    print("Clasificación:", clasificacion)
    print("------------------------")