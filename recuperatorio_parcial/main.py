from validaciones import mostrar_opciones
from validaciones import ingresar_usuario #1
from analisis import buscar_en_cadena #2
from utilidades import contar_caracter #3
from utilidades import buscar_caracter #4
from utilidades import invertir_usuario #5
from analisis import reportar_estadistica #6
from utilidades import verificar_simetria #7
from utilidades import ordenar_caracteres #8


usuario_valido = ""
seguir = "si"

while seguir == "si":
    menu = mostrar_opciones()
    match menu:

        case "1":
            usuario_valido = ingresar_usuario() 

        case "2":
            if usuario_valido != "":
                buscar_en_cadena(usuario_valido)
            else:
                print("Primero debe ingresar un usuario válido\n")

        case "3":
            if usuario_valido != "":
                contar_caracter(usuario_valido)
            else:
                print("Primero debe ingresar un usuario válido\n")
           
        case "4":
            if usuario_valido != "":
                buscar_caracter(usuario_valido)
            else:
                print("Primero debe ingresar un usuario válido\n")

        case "5":
            if usuario_valido != "":
                invertir_usuario(usuario_valido)
            else:
                print("Primero debe ingresar un usuario válido\n")

        case "6":
            if usuario_valido != "":
                reportar_estadistica(usuario_valido)
            else:
                print("Primero debe ingresar un usuario válido\n")

        case "7":
            if usuario_valido != "":
                verificar_simetria(usuario_valido)
            else:
                print("Primero debe ingresar un usuario válido\n")

        case "8":
            if usuario_valido != "":
                ordenar_caracteres(usuario_valido)
            else:
                print("Primero debe ingresar un usuario válido\n")

        case "9":
            print("Gracias por su visita\n")
            seguir = "no"

        case _:
            print("\nNo es una opción válida")


