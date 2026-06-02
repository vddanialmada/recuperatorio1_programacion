def mostrar_opciones() ->str:
    """
    Muestra el menú de opciones a elección del usuario

    returns:
        str: Retorna el valor de la opción elegida por el usuario
    """

    menu = input(
    "\n\nELIJA UNA OPCIÓN INGRESANDO EL NÚMERO: "
    "\n1. Ingresar nombre de usuario\n"
    "2. Validar formato del usuario\n"
    "3. Contar tipos de caracteres\n"
    "4. Buscar carácter específico\n"
    "5. Mostrar usuario espejado\n"
    "6. Generara reporte estadístico\n"
    "7. Verificar si el usuario es simétrico\n"
    "8. Ordenar carácteres del usuario\n"
    "9. Salir\n"
    "INGRESE EL NÚMERO: "
    )

    return menu



def ingresar_usuario() -> str:
    """
    Valida los nombres de usuarios ingresados por el usuario. 

    returns:
        str: Retorna el nombre de usuario validado.
    """
    validacion = 1

    while validacion != 0:
        usuario = input("\nIngrese el usuario: ")
        validacion = 0

        #usuario vacío
        if usuario == "":
            print("El usuario no puede estar vacío\n")
            validacion += 1

        #cantidad de caracteres incorrectos
        elif len(usuario) <6 or len(usuario) >15 :
            print("El usuario debe tener entre 6 y 15 caracteres\n")
            validacion += 1

        #cantidad de caracteres CORRECTOS
        elif 6<= len(usuario) <=15 :
            if usuario[0] >= "0" and usuario[0] <= "9":
                print("El usuario no puede comenzar con un número")
                validacion += 1

            # no puede contener espacios   
            espacios = 0
            buscar_espacio = " "
            for i in range(len(usuario)):
                if usuario[i] == buscar_espacio:
                    espacios += 1
            if espacios != 0:
                print("El nombre de usuario no puede contener espacios")
            
            # Debe contener al menos una letra
            buscar_letras = 0            
            for letra in usuario:
                if ("a" <= letra <= "z") or ("A" <= letra <= "Z"):
                        buscar_letras += 1
            if buscar_letras == 0:
                print("Debe contener al menos una letra\n")
                validacion += 1
            
            # caracteres no válidos
            no_valido = 0
            for i in range(len(usuario)):
                i = usuario[i]
                letra = ("a" <= i <= "z") or ("A" <= i <= "Z") or ("ñ" <= i <= "Ñ")
                numero = (i >= "0" and i <= "9")
                guion = (i == "_")
                punto = (i == ".")
                
                if not (letra or numero or guion or punto):
                    no_valido += 1
            if no_valido != 0:
                print("El nombre usuario sólo puede contener (letras, números, guión bajo o puntos)\n")
                validacion += 1
            
            #salida
            if validacion != 0:
                print("NO PUDIMOS VALIDAR SU USUARIO")
            else:
                print("\nUsuario válido: ",end="")
                print(f"{usuario}")

    return usuario
