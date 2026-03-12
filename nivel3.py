import random


# ============================================================
# 1. Clase Persona
# ============================================================
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludo(self):
        return f"Hola, me llamo {self.nombre} y tengo {self.edad} años."


# ============================================================
# 2. Herencia — Empleado hereda de Persona
# ============================================================
class Empleado(Persona):
    def __init__(self, nombre, edad, salario):
        super().__init__(nombre, edad)
        self.salario = salario

    def saludo(self):
        base = super().saludo()
        return f"{base} Mi salario es ${self.salario:,.2f}."


# ============================================================
# 3. Gestión bancaria — CuentaBancaria
# ============================================================
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0.0):
        self._titular = titular
        self._saldo = saldo_inicial

    def depositar(self, monto):
        if monto <= 0:
            print("El monto a depositar debe ser mayor que cero.")
            return
        self._saldo += monto
        print(f"Depósito de ${monto:,.2f} realizado. Saldo actual: ${self._saldo:,.2f}")

    def retirar(self, monto):
        if monto <= 0:
            print("El monto a retirar debe ser mayor que cero.")
            return
        if monto > self._saldo:
            print("Saldo insuficiente.")
            return
        self._saldo -= monto
        print(f"Retiro de ${monto:,.2f} realizado. Saldo actual: ${self._saldo:,.2f}")

    def consultar_saldo(self):
        print(f"Titular: {self._titular} — Saldo: ${self._saldo:,.2f}")


# ============================================================
# 4. Búsqueda binaria
# ============================================================
def busqueda_binaria(lista, objetivo):
    """Devuelve el índice del objetivo en la lista ordenada, o -1 si no existe."""
    izquierda, derecha = 0, len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1


# ============================================================
# 5. Quicksort
# ============================================================
def quicksort(lista):
    """Devuelve una nueva lista ordenada usando el algoritmo quicksort."""
    if len(lista) <= 1:
        return lista
    pivote = lista[len(lista) // 2]
    menores  = [x for x in lista if x < pivote]
    iguales  = [x for x in lista if x == pivote]
    mayores  = [x for x in lista if x > pivote]
    return quicksort(menores) + iguales + quicksort(mayores)


# ============================================================
# 6. Juego del ahorcado
# ============================================================
PALABRAS_AHORCADO = [
    "python", "programacion", "computadora", "algoritmo",
    "variable", "funcion", "bucle", "diccionario", "clase",
]

DIBUJOS_AHORCADO = [
    # 0 errores
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    # 1 error
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    # 2 errores
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    # 3 errores
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    # 4 errores
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    # 5 errores
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    # 6 errores — ahorcado completo
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
]

MAX_ERRORES = len(DIBUJOS_AHORCADO) - 1


def jugar_ahorcado():
    palabra = random.choice(PALABRAS_AHORCADO)
    letras_correctas = set()
    letras_incorrectas = set()

    print("\n=== JUEGO DEL AHORCADO ===")

    while True:
        errores = len(letras_incorrectas)
        print(DIBUJOS_AHORCADO[errores])

        # Mostrar progreso de la palabra
        progreso = " ".join(l if l in letras_correctas else "_" for l in palabra)
        print(f"Palabra: {progreso}")
        print(f"Letras incorrectas: {', '.join(sorted(letras_incorrectas)) or '—'}")
        print(f"Intentos restantes: {MAX_ERRORES - errores}")

        # Comprobar victoria
        if all(l in letras_correctas for l in palabra):
            print(f"\n¡Felicidades! Adivinaste la palabra: '{palabra}'")
            break

        # Comprobar derrota
        if errores >= MAX_ERRORES:
            print(f"\nJuego terminado. La palabra era: '{palabra}'")
            break

        # Pedir letra
        letra = input("\nIngresa una letra: ").strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print("Por favor, ingresa una sola letra.")
            continue
        if letra in letras_correctas or letra in letras_incorrectas:
            print("Ya ingresaste esa letra, intenta con otra.")
            continue

        if letra in palabra:
            letras_correctas.add(letra)
            print("¡Letra correcta!")
        else:
            letras_incorrectas.add(letra)
            print("Letra incorrecta.")


# ============================================================
# Funciones de demostración para clases/algoritmos
# ============================================================
def demo_persona():
    p = Persona("Lucía", 25)
    print(p.saludo())

def demo_empleado():
    e = Empleado("Carlos", 32, 2500)
    print(e.saludo())

def demo_cuenta():
    cuenta = CuentaBancaria("María López", 1000)
    cuenta.consultar_saldo()
    cuenta.depositar(500)
    cuenta.retirar(200)
    cuenta.retirar(2000)
    cuenta.consultar_saldo()

def demo_busqueda_binaria():
    lista = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72]
    objetivo = int(input(f"Lista: {lista}\nIngresa el número a buscar: "))
    idx = busqueda_binaria(lista, objetivo)
    if idx != -1:
        print(f"El número {objetivo} está en el índice {idx}.")
    else:
        print(f"El número {objetivo} no está en la lista.")

def demo_quicksort():
    lista = [38, 27, 43, 3, 9, 82, 10]
    print(f"Lista original:  {lista}")
    print(f"Lista ordenada:  {quicksort(lista)}")


# ============================================================
# Menú principal
# ============================================================
if __name__ == "__main__":
    ejercicios = {
        "1": ("Clase Persona",        demo_persona),
        "2": ("Herencia (Empleado)",  demo_empleado),
        "3": ("Gestión bancaria",     demo_cuenta),
        "4": ("Búsqueda binaria",     demo_busqueda_binaria),
        "5": ("Quicksort",            demo_quicksort),
        "6": ("Juego del ahorcado",   jugar_ahorcado),
    }

    print("=" * 40)
    print("        NIVEL 3 — Ejercicios")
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
