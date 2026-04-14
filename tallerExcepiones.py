# try:
#     numero = int("no_es_un_numero")
# except ValueError:
#     print("Error de conversion")
# except ZeroDivisionError:
#     print("No se puede dividir por cero")
# except Exception as e:
#     print(f"Error inesperado: {e}")


# try:
#     archivo = open("datos.txt","r")
# except FileNotFoundError:
#     print("Archivo no encontrado")
# else:
# #se ejecuta si no hay excepciones contenido= archivo.read()
#     archivo.close()
# finally:
#     print("limpieza completada")


def dividir_numeros():
    try:
        num1 = float(input("primer numero: "))
        num2 = float(input("segundo numero: "))
        resultado = num1/num2
    except ValueError:
        print("Error: ingresa numeros validos")
    except ZeroDivisionError:
        print("Error: No se puede dividir por cero")
    else:
        print(f"Resultado:{resultado}")
    finally:
        print("Operacion completada")

dividir_numeros()