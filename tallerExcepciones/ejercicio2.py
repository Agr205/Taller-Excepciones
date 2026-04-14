def validar_disponibilidad(inventario, talla, color, tipo):
    if tipo not in inventario:
        raise ValueError("Ese tipo de zapato no existe")
    
    if talla not in inventario[tipo]:
        raise ValueError("Talla no disponible")
    
    if color not in inventario[tipo][talla]:
        raise ValueError("Color no disponible")
    
    return True
inventario = {
    "tenis": {
        38: ["negro", "blanco"],
        40: ["rojo", "negro"]
    },
    "botas": {
        39: ["café", "negro"],
        41: ["negro"]
    }
}
try:
    tipo = input("Tipo de zapato: ").lower()
    talla = int(input("Talla: "))
    color = input("Color: ").lower()

    validar_disponibilidad(inventario, talla, color, tipo)
    print("Producto disponible")

except ValueError as e:
    print(f"Error: {e}")

except Exception:
    print("Ocurrió un error inesperado")