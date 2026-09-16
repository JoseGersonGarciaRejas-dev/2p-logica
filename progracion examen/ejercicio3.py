x = int(input("Ingrese un número (entre 1 y 10): "))

while x < 1 or x > 10:
    print("Error: El número debe estar comprendido entre 1 y 10.")
    x = int(input("Ingrese nuevamente un número entero X (entre 1 y 10): "))

sumatoria = 0

print(f"\n TABLA DE MULTIPLICAR DEL {x} ")

for i in range(1, 13):
    resultado = x * i
    sumatoria = sumatoria + resultado
    print(f"{x} * {i} = {resultado}")

print("-" * 35)
print(f"Total acumulado de la suma: {sumatoria}")