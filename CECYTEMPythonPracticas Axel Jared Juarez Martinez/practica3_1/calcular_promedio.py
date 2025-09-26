# Programa para calcular el promedio de tres números

# Pedir los números al usuario
numero1 = float(input("Ingresa el primer número: "))
numero2 = float(input("Ingresa el segundo número: "))
numero3 = float(input("Ingresa el tercer número: "))

# Calcular el promedio
promedio = (numero1 + numero2 + numero3) / 3

# Mostrar los números, sus tipos y el promedio
print(f"Numero 1: {numero1} (Tipo: {type(numero1)})")
print(f"Numero 2: {numero2} (Tipo: {type(numero2)})")
print(f"Numero 3: {numero3} (Tipo: {type(numero3)})")
print(f"Promedio: {promedio}")
