from datetime import datetime

def calcular_edad(fecha_nacimiento):
    try:
        fecha_nac = datetime.strptime(fecha_nacimiento, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Formato inválido. Usa YYYY-MM-DD")
    hoy = datetime.now()
    if fecha_nac > hoy:
        raise ValueError("La fecha de nacimiento no puede ser futura")
    edad = hoy.year - fecha_nac.year
    if (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day):
        edad -= 1

    return edad


try:
    fecha = input("Ingresa tu fecha de nacimiento (YYYY-MM-DD): ")
    edad = calcular_edad(fecha)
    print(f"Tienes {edad} años ")

except ValueError as e:
    print(f"Error: {e}")