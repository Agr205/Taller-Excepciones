def validar_correo(correo):
    if "@" not in correo:
        raise ValueError("El correo debe contener '@'")
    if "." not in correo:
        raise ValueError("El correo debe contener un dominion .com")
    if correo.startswith("@") or correo.endswith("@"):
        raise ValueError("el "@" no puede estar al inicio o final ")
    return True

try:
    email = input("Ingresa tu correo:")
    validar_correo(email)
    print("Correo valido") 

except ValueError as e:
    print(f"Error: {e}")   
