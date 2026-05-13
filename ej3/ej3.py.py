# Definimos la palabra clave secreta
palabra_secreta = "Python2026"
# Iniciamos la variable de control
intento = ""

# El bucle while continuará mientras el intento sea distinto a la palabra secreta
while intento != palabra_secreta:
    intento = input("Introduce la palabra clave secreta: ")
    
    # Comprobación opcional para dar feedback
    if intento != palabra_secreta:
        print("Palabra incorrecta. Inténtalo de nuevo.")

# Al salir del bucle, significa que la palabra es correcta
print("Identidad verificada. Iniciando sesión...")
