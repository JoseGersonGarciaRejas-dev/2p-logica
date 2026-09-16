n = int(input("Ingrese un número entero N: "))
while n <= 0:
    print("Error: El número debe ser mayor a 0.")
    n = int(input("Ingrese nuevamente un número entero N: "))
a, b = 0, 1
print(f"\nSucesión de Fibonacci ({n} términos):")
for i in range(n):
    if i == n - 1:
        print(a)
    else:
        print(a, end=", ")
    a, b = b, a + b