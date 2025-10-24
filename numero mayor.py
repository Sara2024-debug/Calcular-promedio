# numero_mayor.py

def numero_mayor(a, b):
    """
    Retorna el mayor entre a y b.
    Entradas: a (número), b (número)
    Salida: mayor de los dos (número)
    """
    # Si a es mayor que b, devuelve a; en cualquier otro caso (b >= a), devuelve b.
    return a if a > b else b


# --- Programa principal ---
if __name__ == "__main__":
    print("=== COMPARAR DOS NÚMEROS ===")

    # Pedimos los datos al usuario
    try:
        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))
    except ValueError:
        print("⚠️  Error: ingrese valores numéricos válidos (ej: 10, 3.5).")
        raise SystemExit(1)

    # Llamamos a la función
    mayor = numero_mayor(a, b)

    # Mensaje especial si son iguales
    if a == b:
        print("Los números son iguales:", a)
    else:
        print("El mayor es:", mayor)
# busqueda_secuencial.py

def busqueda_secuencial(vector, dato_buscado):
    for elemento in vector:
        if elemento == dato_buscado:
            return "Elemento encontrado"
    return "No encontrado"


# Programa principal
if __name__ == "__main__":
    # Lista de ejemplo
    vector = [10, 20, 30, 40, 50]

    print("*** BÚSQUEDA SECUENCIAL ***")
    dato = input("Ingrese el número a buscar: ")

    # Convertimos el dato ingresado a número si es posible
    try:
        dato = int(dato)
    except ValueError:
        print("⚠️  Debe ingresar un número entero.")
        exit()

    resultado = busqueda_secuencial(vector, dato)
    print("Resultado:", resultado)