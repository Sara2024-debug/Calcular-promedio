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