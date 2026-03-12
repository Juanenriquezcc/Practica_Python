import random


# 1. Número primo
def es_primo(numero):
    if numero < 2:
        return False
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    return True

def ejercicio1():
    numero = int(input("Ingresa un número entero: "))
    if es_primo(numero):
        print(f"{numero} ES primo.")
    else:
        print(f"{numero} NO es primo.")


# 2. Ordenar lista sin sort()  (burbuja)
def ejercicio2():
    lista = [5, 3, 8, 6, 7]
    print(f"Lista original: {lista}")
    n = len(lista)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    print(f"Lista ordenada: {lista}")


# 3. Adivina el número
def ejercicio3():
    secreto = random.randint(1, 100)
    intentos = 0
    print("Adivina el número secreto entre 1 y 100.")
    while True:
        intento = int(input("Tu intento: "))
        intentos += 1
        if intento < secreto:
            print("Muy bajo, intenta con un número mayor.")
        elif intento > secreto:
            print("Muy alto, intenta con un número menor.")
        else:
            print(f"¡Correcto! El número era {secreto}. Lo lograste en {intentos} intento(s).")
            break


# 4. Frecuencia de palabras
def ejercicio4():
    texto = input("Ingresa un texto: ").lower()
    palabras = texto.split()
    frecuencia = {}
    for palabra in palabras:
        # Eliminar signos de puntuación básicos
        palabra_limpia = ""
        for c in palabra:
            if c.isalpha():
                palabra_limpia += c
        if palabra_limpia:
            frecuencia[palabra_limpia] = frecuencia.get(palabra_limpia, 0) + 1
    print("\nFrecuencia de palabras:")
    for palabra, veces in sorted(frecuencia.items(), key=lambda x: x[1], reverse=True):
        print(f"  '{palabra}': {veces} vez/veces")


# 5. Palíndromo
def es_palindromo(palabra):
    palabra = palabra.lower()
    invertida = ""
    for letra in palabra:
        invertida = letra + invertida
    return palabra == invertida

def ejercicio5():
    palabra = input("Ingresa una palabra: ")
    if es_palindromo(palabra):
        print(f"'{palabra}' SÍ es un palíndromo.")
    else:
        print(f"'{palabra}' NO es un palíndromo.")


# 6. Agenda de contactos
def ejercicio6():
    contactos = {}

    def mostrar_menu():
        print("\n--- Agenda de contactos ---")
        print("  1. Agregar contacto")
        print("  2. Mostrar contactos")
        print("  3. Actualizar contacto")
        print("  4. Eliminar contacto")
        print("  0. Salir")

    while True:
        mostrar_menu()
        opcion = input("Opción: ").strip()

        if opcion == "1":
            nombre = input("Nombre: ").strip()
            telefono = input("Teléfono: ").strip()
            contactos[nombre] = telefono
            print(f"Contacto '{nombre}' agregado.")

        elif opcion == "2":
            if not contactos:
                print("La agenda está vacía.")
            else:
                print("\nContactos:")
                for nombre, telefono in contactos.items():
                    print(f"  {nombre}: {telefono}")

        elif opcion == "3":
            nombre = input("Nombre a actualizar: ").strip()
            if nombre in contactos:
                nuevo_tel = input("Nuevo teléfono: ").strip()
                contactos[nombre] = nuevo_tel
                print(f"Contacto '{nombre}' actualizado.")
            else:
                print("Contacto no encontrado.")

        elif opcion == "4":
            nombre = input("Nombre a eliminar: ").strip()
            if nombre in contactos:
                del contactos[nombre]
                print(f"Contacto '{nombre}' eliminado.")
            else:
                print("Contacto no encontrado.")

        elif opcion == "0":
            print("Saliendo de la agenda.")
            break
        else:
            print("Opción no válida.")


# 7. Archivos de texto
def ejercicio7():
    archivo = "personas.txt"

    # Escribir datos
    personas = [
        ("Carlos", 25),
        ("María", 30),
        ("Pedro", 22),
    ]
    with open(archivo, "w", encoding="utf-8") as f:
        for nombre, edad in personas:
            f.write(f"{nombre},{edad}\n")
    print(f"Datos guardados en '{archivo}'.")

    # Leer y mostrar
    print("\nContenido del archivo:")
    with open(archivo, "r", encoding="utf-8") as f:
        for linea in f:
            nombre, edad = linea.strip().split(",")
            print(f"  Nombre: {nombre} — Edad: {edad}")


# 8. Matriz transpuesta 3x3
def ejercicio8():
    matriz = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    print("Matriz original:")
    for fila in matriz:
        print(" ", fila)

    transpuesta = [[matriz[j][i] for j in range(3)] for i in range(3)]

    print("\nMatriz transpuesta:")
    for fila in transpuesta:
        print(" ", fila)


# 9. Conversor de monedas
def ejercicio9():
    TASA_USD_A_EUR = 0.92      # 1 USD = 0.92 EUR
    TASA_EUR_A_USD = 1 / TASA_USD_A_EUR

    print("Conversor de monedas")
    print("  1. Dólares → Euros")
    print("  2. Euros → Dólares")
    opcion = input("Opción: ").strip()

    if opcion == "1":
        cantidad = float(input("Cantidad en dólares (USD): "))
        resultado = cantidad * TASA_USD_A_EUR
        print(f"  {cantidad:.2f} USD = {resultado:.2f} EUR")
    elif opcion == "2":
        cantidad = float(input("Cantidad en euros (EUR): "))
        resultado = cantidad * TASA_EUR_A_USD
        print(f"  {cantidad:.2f} EUR = {resultado:.2f} USD")
    else:
        print("Opción no válida.")


# 10. Simulación de dados
def ejercicio10():
    LANZAMIENTOS = 100
    conteo_siete = 0

    print(f"Simulando {LANZAMIENTOS} lanzamientos de dos dados...")
    for _ in range(LANZAMIENTOS):
        dado1 = random.randint(1, 6)
        dado2 = random.randint(1, 6)
        if dado1 + dado2 == 7:
            conteo_siete += 1

    probabilidad = (conteo_siete / LANZAMIENTOS) * 100
    print(f"Veces que salió 7: {conteo_siete}/{LANZAMIENTOS}")
    print(f"Probabilidad experimental de obtener 7: {probabilidad:.1f}%")
    print(f"Probabilidad teórica: 16.7%")


# ---- Menú de ejecución ----
if __name__ == "__main__":
    ejercicios = {
        "1":  ("Número primo",           ejercicio1),
        "2":  ("Ordenar lista",          ejercicio2),
        "3":  ("Adivina el número",      ejercicio3),
        "4":  ("Frecuencia de palabras", ejercicio4),
        "5":  ("Palíndromo",             ejercicio5),
        "6":  ("Agenda de contactos",    ejercicio6),
        "7":  ("Archivos de texto",      ejercicio7),
        "8":  ("Matriz transpuesta",     ejercicio8),
        "9":  ("Conversor de monedas",   ejercicio9),
        "10": ("Simulación de dados",    ejercicio10),
    }

    print("=" * 40)
    print("        NIVEL 2 — Ejercicios")
    print("=" * 40)
    for num, (nombre, _) in ejercicios.items():
        print(f"  {num:>2}. {nombre}")
    print("   0. Salir")
    print("=" * 40)

    opcion = input("Selecciona un ejercicio: ").strip()
    if opcion in ejercicios:
        print()
        ejercicios[opcion][1]()
    elif opcion != "0":
        print("Opción no válida.")
