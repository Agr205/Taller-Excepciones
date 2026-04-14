def calcular_nomina(sueldo):
    AUXILIO_TRANSPORTE = 249096

    if sueldo <= 0:
        raise ValueError("El sueldo debe ser mayor a 0")

    pago_quincena = sueldo / 30 * 15

    if sueldo <= 2 * 1750000:  
        auxilio_quincena = AUXILIO_TRANSPORTE / 2
    else:
        auxilio_quincena = 0

    total = pago_quincena + auxilio_quincena

    return pago_quincena, auxilio_quincena, total
try:
    sueldo = float(input("Ingrese su sueldo mensual: "))

    pago, auxilio, total = calcular_nomina(sueldo)

    print(f"Pago por 15 días: ${pago:.2f}")
    print(f"Auxilio de transporte: ${auxilio:.2f}")
    print(f"Total a pagar: ${total:.2f} ")

except ValueError as e:
    print(f"Error: {e}")

except Exception:
    print("Ocurrió un error inesperado")