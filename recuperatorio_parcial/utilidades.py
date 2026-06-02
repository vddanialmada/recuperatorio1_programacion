# 3. Contar tipos de caracteres
def contar_caracter(usuario_valido : str) -> None:
    """
    Cuenta la cantidad de cada tipo de caracteres que contiene el nombre usuario

    Args:
        usuario_valido (str): Recibe por parámetro el nombre usuario que fue ingresado.
    Returns:
        (None): No retorna ningún valor. 
    """

    cantidad_letra = 0
    cantidad_numero = 0
    cantidad_guiones = 0
    cantidad_puntos = 0

    for i in usuario_valido:
        if ("a" <= i <= "z") or ("A" <= i <= "Z"):
            cantidad_letra += 1

        elif "0" <= i <= "9":
            cantidad_numero += 1

        elif i == "_":
            cantidad_guiones += 1

        elif i == ".":
            cantidad_puntos += 1

    print("\nCANTIDAD DE TIPOS DE CARACTERES EN EL USUARIO INGRESADO\n")
    print(f"Cantidad de LETRAS : ({cantidad_letra}) ")
    print(f"Cantidad de NÚMEROS : ({cantidad_numero})")
    print(f"Cantidad de GUION BAJO : ({cantidad_guiones}) ")
    print(f"Cantidad de PUNTOS : ({cantidad_puntos}) \n")


# 4. Buscar carácter específico
def buscar_caracter(usuario_valido : str) -> None:
    """
    Busca un caracter, que se ingresa de forma manual en el nombre usuario.

    Args:
        usuario_valido (str): Recibe por parámetro el nombre usuario que fue ingresado.
    Returns:
        (None): No retorna ningún valor.
    """

    caracter_a_buscar = input("\nElija un carácter a buscar en el usuario ingresado: ")

    contador = 0
    for i in range(len(usuario_valido)):
        if usuario_valido[i] == caracter_a_buscar:
            contador += 1

    print(f'\nEl carácter "{caracter_a_buscar}" aparece "{contador}" veces\n')
    if contador != 0:
        print(f"Aparece en la posición:")
        for i in range(len(usuario_valido)):
            if usuario_valido[i] == caracter_a_buscar:
                posiciones = i
                print(f"{posiciones}")


# 5. Mostrar usuario espejado
def invertir_usuario(usuario_valido : str) -> None:
    """
    Muestra el nombre usuario. luego el mismo pero invertido y concatenado al original, de manera espejada.

    Args:
        usuario_valido (str): Recibe por parámetro el nombre usuario que fue ingresado.
    Returns:
        (None): No retorna ningún valor.
    """

    usuario_invertido = " "
    for i in range(len(usuario_valido) - 1, -1, -1):
        usuario_invertido += usuario_valido[i]

    print(f"El nombre de usuario es : {usuario_valido} \n")
    print(
        f"El usuario espejado quedaría de la siguiente manera : {usuario_invertido + usuario_valido}"
    )


# 7. Verificar si el usuario es simétrico
def verificar_simetria(usuario_valido : str) -> None:
    """
    Verifica si el nombre usuario es simétrico y si las dos mitades valen iguales.

     Args:
        usuario_valido (str): Recibe por parámetro el nombre usuario que fue ingresado.
    Returns:
        (None): No retorna ningún valor.
    """

    largo = len(usuario_valido)

    if largo % 2 != 0:
        print('El usuario ingresado "NO ES SIMÉTRICO"')
    else:
        mitad_usuario = largo // 2
        simetrico = 0

        for i in range(mitad_usuario):
            usuario_valido[i] == usuario_valido[i + mitad_usuario]
            simetrico += 1

        if simetrico != 0 and usuario_valido[i] == usuario_valido[i + mitad_usuario]:
            print('\nEl usuario es : "SIMÉTRICO"')
        else:
            print('"LA LONGITUD DE LAS MITADES SON IGUALES PERO NO ES SIMÉTRICO"')


#8. Ordenar carácteres del usuario
def ordenar_caracteres(usuario_valido : str) -> None:
    """
    Ordena los caracteres del nombre usuario de manera ascendente/descendente.(código ASCII).
    De manera manual.

     Args:
        usuario_valido (str): Recibe por parámetro el nombre usuario que fue ingresado.
    Returns:
        (None): No retorna ningún valor.
    """

    print("\nELIJA EL MODO QUE QUIERA ORDENAR LOS CARACTERES")
    modo = input(
        "1. De manera ascendente\n"
        "2. De manera descendente\n" 
        "Ingrese el número: "
    )

    if modo == "1":
        usuario_n = []
        for i in range(len(usuario_valido)):
            usuario_n += usuario_valido[i]
        n = len(usuario_n)
        for i in range(n):
            for j in range(n - i - 1):
                if usuario_n[j] > usuario_n[j + 1]:
                    momentaneo = usuario_n[j]
                    usuario_n[j] = usuario_n[j + 1]
                    usuario_n[j + 1] = momentaneo

        resultado = ""
        for i in range(len(usuario_n)):
            resultado += usuario_n[i]

    elif modo == "2":
        usuario_n = []
        for i in range(len(usuario_valido)):
            usuario_n += usuario_valido[i]
        n = len(usuario_n)
        for i in range(n):
            for j in range(n - i - 1):
                if usuario_n[j] < usuario_n[j + 1]:
                    momentaneo = usuario_n[j]
                    usuario_n[j] = usuario_n[j + 1]
                    usuario_n[j + 1] = momentaneo

        resultado = ""
        for i in range(len(usuario_n)):
            resultado += usuario_n[i]
    else:
        print("NO ELEIGIO NINGUNA DE LAS OPCIONES")

    print(f"{resultado}")
