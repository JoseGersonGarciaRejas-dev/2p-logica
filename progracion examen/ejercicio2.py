try:
    print("--- CONTROL DE PARQUEO TARIFADO ---")
    print("1: Auto (10 Bs/h)")
    print("2: Moto (5 Bs/h)")
    print("3: Camión (20 Bs/h)")

    tipo = input("Seleccione el tipo de vehículo (1, 2 o 3): ").strip()
    if tipo not in ("1", "2", "3"):
        raise ValueError

    horas = float(input("Ingrese las horas de parqueo: "))
    if horas <= 0:
        raise ValueError

    if tipo == "1":
        vehiculo = "Auto"
        tarifa_base = 10
    elif tipo == "2":
        vehiculo = "Moto"
        tarifa_base = 5
    else:
        vehiculo = "Camión"
        tarifa_base = 20

    subtotal = tarifa_base * horas

    if horas > 4:
        recargo = subtotal * 0.15
    else:
        recargo = 0.0

    total_pagar = subtotal + recargo

    print("\n" + "=" * 35)
    print("        DETALLE DE COBRO")
    print("=" * 35)
    print(f"Tipo de vehículo: {vehiculo}")
    print(f"Horas de parqueo: {horas:.2f} h")
    print(f"Tarifa por hora:  {tarifa_base} Bs.")
    print(f"Subtotal:         {subtotal:.2f} Bs.")
    print(f"Recargo (15%):    {recargo:.2f} Bs.")
    print("-" * 35)
    print(f"MONTO FINAL:      {total_pagar:.2f} Bs.")
    print("=" * 35)

except ValueError:
    print("\nError: Ingrese una opción válida (1, 2 o 3) y horas mayores a 0.")