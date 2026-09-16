from validor import verificar_acceso

try:
    print(" INICIO DE SESIÓN ")
    usuario = input("Ingrese su usuario: ").strip()
    clave = input("Ingrese su contraseña: ").strip()

    if usuario == "" or clave == "":
        raise ValueError

    if verificar_acceso(usuario, clave):
        print("\nAcceso concedido")
    else:
        print("\nAcceo denegado")

except ValueError:
    print("\nError: El usuario y la contraseña no pueden estar vacíos.")