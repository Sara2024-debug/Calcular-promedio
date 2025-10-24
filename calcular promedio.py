# Calcular promedio

def calcular_promedio(Lista_notas):
    """
    Calcular el promedio de una lista de notas numéricas.
    Entrada: Lista_notas (lista de números)
    Salida: promedio (float)
    """
    if len(Lista_notas) == 0:
        return 0  # evita división por cero
    
    suma = 0
    for nota in Lista_notas:
        suma += nota
        
    promedio = suma / len(Lista_notas)
    return promedio


# --- Programa principal ---
if __name__ =="__main__":
    print("=== CÁLCULO DE PROMEDIO ===")
    print("Ingrese las notas separadas por comas (ejemplo: 3.5,4.0,2.8,5.0)")

    entrada = input("Notas: ")
    try:
        # Convertimos la entrada de texto a lista de números 
        Lista_notas = [float(x) for x in entrada.split(",")]
    except ValueError:
        print("⚠  Error: asegúrate de ingresar solo números separados por comas.")
        exit()

    resultado = calcular_promedio(Lista_notas)
    print("El promedio de las notas es:", round(resultado, 2))