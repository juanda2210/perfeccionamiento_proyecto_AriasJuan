boolPrincipal = True
usuarioCoordinador = "coordinadorcampus"
contrasenaCoordinador = "campus123"
while boolPrincipal:

    print("\n===== CAMPUSLANDS - MENU PRINCIPAL =====")
    print("1. Coordinador")
    print("2. Camper")
    print("3. Trainer")
    print("4. Salir")

    try:
        menuPrincipal = int(input("Seleccione una opción: "))

        if menuPrincipal == 1:
            print("Accediendo al módulo Coordinador...")

            print("\n===== INICIO DE SESIÓN COORDINADOR =====")

            usuarioIngresado = input("Ingrese usuario: ")
            contrasenaIngresada = input("Ingrese contraseña: ")

            if usuarioIngresado == usuarioCoordinador and contrasenaIngresada == contrasenaCoordinador:
                print("Acceso concedido. Bienvenido Coordinador.")
                # Aquí luego llamaremos al menú del coordinador
                

            else:
                print("Usuario o contraseña incorrectos.")

        elif menuPrincipal == 2:
            print("Accediendo al módulo Camper...")

        elif menuPrincipal == 3:
            print("Accediendo al módulo Trainer...")

        elif menuPrincipal == 4:
            print("Saliendo del sistema...")
            boolPrincipal = False

        else:
            print("Opción no válida. Intente nuevamente.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")