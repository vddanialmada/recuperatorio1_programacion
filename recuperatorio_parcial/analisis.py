# 2. Validar formato del usuario
def buscar_en_cadena(usuario_valido : str) -> None:
    """
    Valida si el nombre usuario tiene un un formato (Básico, Intermedio, Avanzado o sin categoría)

    Args:
        usuario_valido (str): Recibe por parámetro el nombre usuario que fue ingresado.
    Returns:
        (None): No retorna ningún valor. 
    """
    buscar_letra = "abcdefghijklmnñopqrstuvwxyzABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
    buscar_numero = "0123456789"
    buscar_simbolo = "._"
    cantidad_letras = 0
    cantidad_numeros= 0
    cantidad_simbolos= 0
    ultimo_caracter = 0
    largo = len(usuario_valido)

    #cantidad de letras
    for i in range(len(usuario_valido)):
        for j in range(len(buscar_letra)):
            if usuario_valido[i] == buscar_letra[j]:
                cantidad_letras += 1

    # cantidad de números,
    for i in range(len(usuario_valido)):
        for j in range(len(buscar_numero)):
            if usuario_valido[i] == buscar_numero[j]:
                cantidad_numeros += 1

    # cantidad de símbolos,
    for i in range(len(usuario_valido)):
        for j in range(len(buscar_simbolo)):
            if usuario_valido[i] == buscar_simbolo[j]:
                cantidad_simbolos += 1

    for i in range(len(buscar_simbolo)):
        if usuario_valido[-1] == buscar_simbolo[i]:
            ultimo_caracter += 1
            
    if 6 <= largo <= 8 and cantidad_numeros == 0 and cantidad_simbolos == 0:
        print("Nombre de usuario \"BÁSICO\"")

    elif largo >= 8 and cantidad_letras > 0 and cantidad_numeros > 0 and cantidad_simbolos == 0:
        print("Nombre de usuario \"INTERMEDIO\"")

    elif largo >= 12 and cantidad_letras > 0 and cantidad_numeros > 0 and cantidad_simbolos > 0 and ultimo_caracter == 0:
            print("Nombre de usuario \"AVANZADO\"")
    else:
        print("Nombre de usuario \"SIN CATEGORÍA\"")

        
    

# 6. Generear reporte estadístico
def reportar_estadistica(usuario_valido) -> str:
    """muestra muestra el porcentaje de cada tipo de caracteres
        que contiene el nombre usuario

    Args:
        (str) , cadena de caracteres que ingresa el usuario
    returns:
    """

    buscar_letra = "abcdefghijklmnñopqrstuvwxyzABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
    buscar_numero = "0123456789"
    buscar_simbolo = "._"
    longitud = 0
    cantidad_letras = 0
    cantidad_numeros= 0
    cantidad_simbolos= 0

    for i in usuario_valido:
        longitud += 1

    #cantidad de letras
    for i in range(len(usuario_valido)):
        for j in range(len(buscar_letra)):
            if usuario_valido[i] == buscar_letra[j]:
                cantidad_letras += 1

    # cantidad de números,
    cantidad = 0
    for i in range(len(usuario_valido)):
        for j in range(len(buscar_numero)):
            if usuario_valido[i] == buscar_numero[j]:
                cantidad_numeros += 1

    # cantidad de símbolos,
    cantidad = 0
    for i in range(len(usuario_valido)):
        for j in range(len(buscar_simbolo)):
            if usuario_valido[i] == buscar_simbolo[j]:
                cantidad_simbolos += 1
            

    porcentaje_simbolos = (cantidad_simbolos / (len(usuario_valido))) * 100
    porcentaje_letras = (cantidad_letras / (len(usuario_valido))) * 100
    porcentaje_numeros = (cantidad_numeros / (len(usuario_valido))) * 100
    print(f"\nLa longitud del nombre usuario ingresado es de: \"{longitud}\" caracteres")
    print(f"El porcentaje de \"números\" ingresados es de: \"{porcentaje_numeros}\"%")
    print(f"El porcentaje de \"letras\" ingresadas es de: \"{porcentaje_letras}\"%")
    print(f"El porcentaje de \"simbolos\" ingresados es de: \"{porcentaje_simbolos}\"%")

    # Letras repetidas
    cantidad_repeticiones = 0
    for i in range(len(usuario_valido) - 1):
        if usuario_valido[i] == usuario_valido[i + 1]:
            cantidad_repeticiones += 1
        else:
            if cantidad_repeticiones > 0:
                print(
                    f"Cantidad de veces que se repite el caracter: ({usuario_valido[i]}), es: ({cantidad_repeticiones})"
                )

            cantidad_repeticiones = 0
    if cantidad_repeticiones > 0:
        print(
            f"Cantidad de veces que se repite el caracter: ({usuario_valido[i]}), es: ({cantidad_repeticiones})"
        )

