nombre = input("¿Cuál es tu nombre? ")
hora = int(input("¿Qué hora es? (0-23): "))

if 0 <= hora < 12:
    print(f"Buenos días, {nombre}")
elif 12 <= hora < 18:
    print(f"Buenas tardes, {nombre}")
elif 18 <= hora <= 23:
    print(f"Buenas noches, {nombre}")
else:
    print("Hora no válida.")
