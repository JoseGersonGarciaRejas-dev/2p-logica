# Solicitamos la edad al usuario
# Usamos int() para convertir la entrada a un número entero
try:
    edad = int(input("Por favor, ingresa tu edad: "))

    # Desafío: Validación de número negativo
    if edad < 0:
        print("Error: Edad no válida (no puedes tener una edad negativa).")
    # Estructura IF/ELSE para el control de acceso
    elif edad >= 18:
        print("Acceso concedido al sistema.")
    else:
        print("Acceso denegado: Eres menor de edad.")

except ValueError:
    print("Error: Por favor, ingresa un número válido.")
