def guardar_palabras():
    palabras = []
    try:
        for i in range(10):
            palabra = input(f"Ingrese la palabra {i+1}: ").strip()
            if palabra == "":
                raise ValueError("No puedes ingresar palabras vacías")
            palabras.append(palabra)
        with open("palabras.txt", "w") as archivo:
            for p in palabras:
                archivo.write(p + "\n")

        print("Palabras guardadas correctamente en palabras.txt ✅")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception:
        print("Ocurrió un error inesperado")


guardar_palabras()