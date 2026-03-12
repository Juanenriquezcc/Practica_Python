# ============================================================
# NIVEL 1
# ============================================================

# 1. Número par o impar
def ejercicio1():
    numero = int(input("Ingresa un número entero: "))
    if numero % 2 == 0:
        print(f"{numero} es par.")
    else:
        print(f"{numero} es impar.")


# 2. Máximo de tres números
def ejercicio2():
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    c = float(input("Ingresa el tercer número: "))

    maximo = a
    if b > maximo:
        maximo = b
    if c > maximo:
        maximo = c

    print(f"El mayor de los tres números es: {maximo}")


# 3. Tabla de multiplicar
def ejercicio3():
    numero = int(input("Ingresa un número para ver su tabla de multiplicar: "))
    print(f"\nTabla de multiplicar del {numero}:")
    for i in range(1, 11):
        print(f"  {numero} x {i} = {numero * i}")


# 4. Contador de vocales
def ejercicio4():
    palabra = input("Ingresa una palabra: ").lower()
    vocales = "aeiouáéíóú"
    contador = 0
    for letra in palabra:
        if letra in vocales:
            contador += 1
    print(f"La palabra '{palabra}' tiene {contador} vocal(es).")


# 5. Invertir texto (sin slicing [::-1])
def ejercicio5():
    texto = input("Ingresa una palabra o frase: ")
    invertido = ""
    for letra in texto:
        invertido = letra + invertido
    print(f"Texto invertido: {invertido}")


# 6. Factorial con bucle for
def ejercicio6():
    numero = int(input("Ingresa un número entero positivo: "))
    if numero < 0:
        print("El número debe ser positivo.")
        return
    factorial = 1
    for i in range(1, numero + 1):
        factorial *= i
    print(f"El factorial de {numero} es: {factorial}")


# 7. Lista de cuadrados del 1 al 10
def ejercicio7():
    cuadrados = []
    for i in range(1, 11):
        cuadrados.append(i ** 2)
    print(f"Lista de cuadrados del 1 al 10: {cuadrados}")


# 8. Diccionario de estudiantes
def ejercicio8():
    estudiante = {
        "nombre": "Ana García",
        "edad": 20,
        "nota": 9.5
    }
    print("Datos del estudiante:")
    for clave, valor in estudiante.items():
        print(f"  {clave.capitalize()}: {valor}")


# ---- Menú de ejecución ----
if __name__ == "__main__":
    ejercicios = {
        "1": ("Número par o impar",        ejercicio1),
        "2": ("Máximo de tres números",    ejercicio2),
        "3": ("Tabla de multiplicar",      ejercicio3),
        "4": ("Contador de vocales",       ejercicio4),
        "5": ("Invertir texto",            ejercicio5),
        "6": ("Factorial",                 ejercicio6),
        "7": ("Lista de cuadrados",        ejercicio7),
        "8": ("Diccionario de estudiantes",ejercicio8),
    }

    print("=" * 40)
    print("        NIVEL 1 — Ejercicios")
    print("=" * 40)
    for num, (nombre, _) in ejercicios.items():
        print(f"  {num}. {nombre}")
    print("  0. Salir")
    print("=" * 40)

    opcion = input("Selecciona un ejercicio: ").strip()
    if opcion in ejercicios:
        print()
        ejercicios[opcion][1]()
    elif opcion != "0":
        print("Opción no válida.")
